"""Render the secondary pane: a terminal-style live view of the proxy capture.

The pane is generated from the real mitmproxy log, on the video's timeline, so
what it shows is what was actually captured, at the moment it was captured.

    python3 -m vh.terminal_pane --log out/demo/proxy.jsonl \
        --timeline out/demo/timeline.json --out out/demo/term.mp4
"""
import argparse
import json
import subprocess
from datetime import datetime
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from . import config
from .proxy_summary import load

FPS = 5
PAD = 14
HEAD_H = 38
FOOT_H = 28
LINE_H = 19
FONT_SIZE = 13

BG = (11, 15, 20)
HEAD_BG = (18, 24, 33)
FG = (201, 209, 217)
DIM = (110, 118, 129)
GREEN = (126, 231, 135)
RED = (255, 123, 114)
AMBER = (210, 153, 34)
BLUE = (121, 192, 255)
PURPLE = (210, 168, 255)
CYAN = (86, 214, 214)


def _status_colour(code):
    if code >= 500:
        return RED
    if code >= 400:
        return RED
    if code >= 300:
        return AMBER
    return GREEN


def _method_colour(m):
    return {"GET": BLUE, "POST": PURPLE, "PUT": AMBER, "DELETE": RED}.get(m, CYAN)


def _human(n):
    if n < 1024:
        return f"{n}B"
    if n < 1024 * 1024:
        return f"{n / 1024:.1f}kB"
    return f"{n / 1048576:.1f}MB"


def _clip(text, font, width):
    if font.getlength(text) <= width:
        return text
    while text and font.getlength(text + "…") > width:
        text = text[:-1]
    return text + "…"


def build_lines(flows, session_start_wall, offset, max_lines):
    """Rows to print, each with the video time it should appear at."""
    rows = []
    for f in flows:
        vt = (f["t_start"] - session_start_wall) + offset
        stamp = datetime.fromtimestamp(f["t_start"]).strftime("%H:%M:%S.%f")[:-3]
        rows.append({
            "t": round(max(0.0, vt), 3),
            "stamp": stamp,
            "method": f["method"],
            "status": f["status"],
            "path": f["path"],
            "bytes": f.get("resp_body_len", 0),
            "ms": f["duration_ms"],
        })
    return rows


def render_frame(rows, t, total, count_all, bytes_all, log_name):
    W, H = config.TERM_W_PX, config.TERM_H_PX
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    mono = ImageFont.truetype(config.FONT_MONO, FONT_SIZE)
    mono_b = ImageFont.truetype(config.FONT_MONO_BOLD, FONT_SIZE)
    small = ImageFont.truetype(config.FONT_MONO, 11)

    # header
    d.rectangle([0, 0, W, HEAD_H], fill=HEAD_BG)
    d.text((PAD, 11), "pane 2 · proxy capture", font=mono_b, fill=(159, 182, 207))
    live = "live" if count_all else "idle"
    d.text((W - PAD - small.getlength(live), 13), live, font=small,
           fill=GREEN if count_all else DIM)

    visible = [r for r in rows if r["t"] <= t]
    max_rows = (H - HEAD_H - FOOT_H - 8) // LINE_H
    visible = visible[-max_rows:]

    y = HEAD_H + 8
    if not visible:
        d.text((PAD, y), "waiting for traffic…", font=mono, fill=DIM)
    for r in visible:
        x = PAD
        d.text((x, y), r["stamp"], font=mono, fill=DIM)
        x += mono.getlength("00:00:00.000") + 8
        d.text((x, y), f"{r['method']:<4}", font=mono, fill=_method_colour(r["method"]))
        x += mono.getlength("POST ") + 4
        d.text((x, y), f"{r['status']:>3}", font=mono_b, fill=_status_colour(r["status"]))
        x += mono.getlength(" 200") + 8
        size_txt = _human(r["bytes"])
        avail = W - PAD - x - mono.getlength(" " + size_txt) - 6
        d.text((x, y), _clip(r["path"], mono, avail), font=mono, fill=FG)
        d.text((W - PAD - mono.getlength(size_txt), y), size_txt, font=mono, fill=DIM)
        y += LINE_H

    # cursor
    if int(t * 2) % 2 == 0:
        d.rectangle([PAD, y + 1, PAD + 8, y + LINE_H - 4], fill=(90, 170, 120))

    # footer
    d.line([0, H - FOOT_H, W, H - FOOT_H], fill=(30, 38, 48))
    foot = f"{count_all} requests · {_human(bytes_all)} · {log_name}"
    d.text((PAD, H - FOOT_H + 8), _clip(foot, small, W - 2 * PAD), font=small, fill=DIM)

    # progress bar under header
    frac = 0 if total <= 0 else min(1.0, t / total)
    d.rectangle([0, HEAD_H - 2, int(W * frac), HEAD_H], fill=(31, 111, 235))
    return img


def build(log_path, timeline_path, out_path, dump_frames=None):
    tl = json.loads(Path(timeline_path).read_text(encoding="utf-8"))
    _, flows, _ = load(log_path)
    offset = tl["offset"]
    total = float(tl["video_duration"])
    s0 = tl["session_start_wall"]
    rows = build_lines(flows, s0, offset, 30)
    bytes_all = sum(r["bytes"] for r in rows)

    n_frames = max(1, int(round(total * FPS)))
    cmd = ["ffmpeg", "-y", "-v", "error",
           "-f", "rawvideo", "-pix_fmt", "rgb24",
           "-s", f"{config.TERM_W_PX}x{config.TERM_H_PX}", "-r", str(FPS), "-i", "-",
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
           "-pix_fmt", "yuv420p", "-r", str(config.FPS), "-t", f"{total:.3f}",
           str(out_path)]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    frames_dir = Path(dump_frames) if dump_frames else None
    if frames_dir:
        frames_dir.mkdir(parents=True, exist_ok=True)
    try:
        for i in range(n_frames):
            t = i / FPS
            shown = [r for r in rows if r["t"] <= t]
            img = render_frame(shown, t, total, len(shown), bytes_all, Path(log_path).name)
            if frames_dir:
                img.save(frames_dir / f"{i:05d}.png")
            proc.stdin.write(img.tobytes())
        proc.stdin.close()
        rc = proc.wait()
    finally:
        if proc.poll() is None:
            proc.kill()
    if rc != 0:
        raise SystemExit(f"ffmpeg failed building the terminal pane (exit {rc})")
    return {"out": str(out_path), "frames": n_frames, "rows": len(rows), "duration": total}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--log", required=True)
    ap.add_argument("--timeline", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--dump-frames", default=None)
    a = ap.parse_args()
    print(json.dumps(build(a.log, a.timeline, a.out, a.dump_frames), indent=1))


if __name__ == "__main__":
    main()
