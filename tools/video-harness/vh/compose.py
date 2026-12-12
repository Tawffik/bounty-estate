"""Compositor: screen recording + secondary pane + burned-in captions -> one mp4.

    python3 -m vh.compose --video out/demo/session.webm --secondary out/demo/term.mp4 \
        --captions out/demo/captions.json --out out/demo/demo.mp4 \
        --title "video-harness · demo" --subtitle "http://127.0.0.1:8099"

Layout and typography come from vh.config. Every piece of static text is
written to a file and pulled in with drawtext's textfile= option, so no caption
or URL ever has to survive a round of ffmpeg escaping.
"""
import argparse
import json
import subprocess
from pathlib import Path

from . import config as C

TS_TEXT = (r"t=%{eif\:trunc(t/60)\:d\:2}" r"\:"
           r"%{eif\:mod(trunc(t)\,60)\:d\:2}" "."
           r"%{eif\:trunc(mod(t\,1)*10)\:d}")


def _textfile(dirpath: Path, name: str, text: str) -> str:
    p = dirpath / f"_{name}.txt"
    p.write_text(text, encoding="utf-8")
    return str(p)


def _filter_script(doc, title, subtitle, text_dir: Path):
    D = doc["video_duration"]
    segs = doc["segments"]
    n = len(segs)
    text_dir.mkdir(parents=True, exist_ok=True)

    parts = [
        f"color=c={C.C_CANVAS}:s={C.W}x{C.H}:r={C.FPS}:d={D:.3f}[canvas]",
        (f"[0:v]fps={C.FPS},scale={C.MAIN_W}:{C.PANE_H}:force_original_aspect_ratio=decrease,"
         f"pad={C.MAIN_W}:{C.PANE_H}:(ow-iw)/2:(oh-ih)/2:color=0x1a1f27,setsar=1[main]"),
        (f"[1:v]fps={C.FPS},scale={C.TERM_W}:{C.PANE_H}:force_original_aspect_ratio=increase,"
         f"crop={C.TERM_W}:{C.PANE_H},setsar=1[term]"),
        f"[canvas][main]overlay={C.MAIN_X}:{C.PANE_Y}[o1]",
        f"[o1][term]overlay={C.TERM_X}:{C.PANE_Y}[o2]",
    ]

    # frame chrome: pane borders, title strip, caption band
    chrome = [
        f"drawbox=x={C.MAIN_X}:y={C.PANE_Y}:w={C.MAIN_W}:h={C.PANE_H}:color={C.C_PANE_BORDER}:t=2",
        f"drawbox=x={C.TERM_X}:y={C.PANE_Y}:w={C.TERM_W}:h={C.PANE_H}:color={C.C_PANE_BORDER}:t=2",
        f"drawbox=x=0:y=0:w={C.W}:h={C.TITLE_H}:color={C.C_TITLE}:t=fill",
        f"drawbox=x=0:y={C.BAND_Y}:w={C.W}:h={C.BAND_H}:color={C.C_BAND}:t=fill",
        f"drawbox=x=0:y={C.BAND_Y}:w={C.W}:h=3:color={C.C_PANE_BORDER}:t=fill",
        "drawtext=fontfile={f}:textfile='{tf}':fontsize=26:fontcolor={c}:x=32:y=18".format(
            f=C.FONT_BOLD, tf=_textfile(text_dir, "title", title), c=C.C_TEXT),
    ]
    if subtitle:
        chrome.append(
            "drawtext=fontfile={f}:textfile='{tf}':fontsize=22:fontcolor={c}:x=w-tw-32:y=21".format(
                f=C.FONT_MONO, tf=_textfile(text_dir, "subtitle", subtitle), c=C.C_MUTED))

    for s in segs:
        enable = f"enable='between(t,{s['t_start']:.3f},{s['t_end']:.3f})'"
        chrome.append(
            "drawtext=fontfile={f}:textfile='{tf}':fontsize={fs}:fontcolor={col}:"
            "line_spacing=12:x=(w-text_w)/2:y={y}:{en}".format(
                f=C.FONT_BOLD, tf=s["text_file"], fs=s["font_size"],
                col=C.C_TEXT, y=C.CAP_Y0, en=enable))
        chrome.append(
            "drawtext=fontfile={f}:textfile='{tf}':fontsize={fs}:fontcolor={col}:"
            "x={px}:y={y}:{en}".format(
                f=C.FONT_MONO, tf=_textfile(text_dir, f"seg{s['index']:02d}", f"segment {s['index']} of {n}"),
                fs=C.TS_FONT_SIZE, col=C.C_MUTED, px=C.TS_PAD_X, y=C.TS_Y, en=enable))

    # the clock runs for the whole video, so every frame carries its own timestamp
    chrome.append(
        "drawtext=fontfile={f}:text='{t}':fontsize={fs}:fontcolor={col}:"
        "x=w-tw-{px}:y={y}".format(f=C.FONT_MONO, t=TS_TEXT, fs=C.TS_FONT_SIZE,
                                   col=C.C_TEXT, px=C.TS_PAD_X, y=C.TS_Y))

    parts.append("[o2]" + ",".join(chrome) + "[v]")
    return ";\n".join(parts) + "\n"


def build(video, secondary, captions_path, out, title="video-harness", subtitle=""):
    doc = json.loads(Path(captions_path).read_text(encoding="utf-8"))
    D = doc["video_duration"]
    out = Path(out)
    text_dir = out.parent / "caps"
    script_path = out.with_suffix(".filter.txt")
    script_path.write_text(_filter_script(doc, title, subtitle, text_dir), encoding="utf-8")

    cmd = [
        "ffmpeg", "-y", "-v", "error", "-stats",
        "-i", str(video), "-i", str(secondary),
        "-filter_complex_script", str(script_path),
        "-map", "[v]", "-t", f"{D:.3f}",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
        "-profile:v", "high", "-level", "4.1", "-pix_fmt", "yuv420p",
        "-g", "50", "-r", str(C.FPS),
        "-movflags", "+faststart",
        "-metadata", f"title={title}",
        str(out),
    ]
    print("  ffmpeg compose ...", flush=True)
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        raise SystemExit("ffmpeg compose failed:\n" + (proc.stderr or "")[-3000:])
    return {"out": str(out), "filter_script": str(script_path), "duration": D,
            "segments": len(doc["segments"])}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--video", required=True)
    ap.add_argument("--secondary", required=True)
    ap.add_argument("--captions", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--title", default="video-harness")
    ap.add_argument("--subtitle", default="")
    a = ap.parse_args()
    print(json.dumps(build(a.video, a.secondary, a.captions, a.out, a.title, a.subtitle), indent=1))


if __name__ == "__main__":
    main()
