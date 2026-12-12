"""Turn driver steps + timeline into caption segments that are guaranteed to fit.

Every caption is wrapped with the real font metrics to the caption band's safe
width, and the build fails if a caption cannot be made to fit in the allowed
number of lines. The compositor and the verifier both read the resulting
captions.json, so what is burned in and what is checked are the same words.

    python3 -m vh.captions --events out/demo/events.jsonl \
        --timeline out/demo/timeline.json --out out/demo/captions.json
"""
import argparse
import json
from pathlib import Path

from PIL import ImageFont

from . import config


class CaptionTooLong(Exception):
    pass


def _font(size):
    return ImageFont.truetype(config.FONT_BOLD, size)


def wrap(text, size, max_width):
    """Greedy word wrap using the font's own metrics. Returns a list of lines."""
    font = _font(size)
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if font.getlength(trial) <= max_width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def fit(text, max_width, max_lines=config.CAP_MAX_LINES):
    """Wrap at the default size, shrinking once, then fail loudly."""
    for size in (config.CAP_FONT_SIZE, config.CAP_FONT_MIN):
        lines = wrap(text, size, max_width)
        if len(lines) <= max_lines:
            widest = max(_font(size).getlength(l) for l in lines)
            if widest <= max_width:
                return lines, size, round(widest, 1)
    raise CaptionTooLong(
        f"caption does not fit in {max_lines} lines at {config.CAP_FONT_MIN}px: {text!r}")


def build(events_path, timeline_path, out_dir, min_segment=0.4):
    out_dir = Path(out_dir)
    caps_dir = out_dir / "caps"
    caps_dir.mkdir(parents=True, exist_ok=True)

    steps, session = [], None
    for line in Path(events_path).read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        rec = json.loads(line)
        if rec.get("kind") == "step":
            steps.append(rec)
        elif rec.get("kind") == "session":
            session = rec
    tl = json.loads(Path(timeline_path).read_text(encoding="utf-8"))
    D = tl["video_duration"]
    off = tl["offset"]

    captioned = [s for s in steps if s.get("caption")]
    if not captioned:
        raise SystemExit("no step carries a caption; nothing to burn in")

    max_width = config.W - 2 * config.CAP_PAD_X
    segments = []
    for i, s in enumerate(captioned):
        start = 0.0 if i == 0 else max(0.0, round(s["t_start"] + off, 3))
        if i + 1 < len(captioned):
            end = round(captioned[i + 1]["t_start"] + off, 3)
        else:
            end = round(D, 3)
        end = min(end, D)
        if end - start < min_segment:
            raise SystemExit(
                f"segment {i + 1} is only {end - start:.2f}s long "
                f"(step {s['index']} needs a longer dwell_ms)")
        lines, size, widest = fit(s["caption"], max_width)
        tf = caps_dir / f"cap_{i + 1:02d}.txt"
        tf.write_text("\n".join(lines), encoding="utf-8")
        segments.append({
            "index": i + 1,
            "step_index": s["index"],
            "caption": s["caption"],
            "lines": lines,
            "font_size": size,
            "text_width_px": widest,
            "text_file": str(tf),
            "t_start": start,
            "t_end": end,
            "duration": round(end - start, 3),
        })

    doc = {
        "video_duration": D,
        "offset": off,
        "band": {"y": config.BAND_Y, "h": config.BAND_H,
                 "pad_x": config.CAP_PAD_X, "max_width": max_width},
        "segments": segments,
    }
    out = out_dir / "captions.json"
    out.write_text(json.dumps(doc, indent=1), encoding="utf-8")
    return doc


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--events", required=True)
    ap.add_argument("--timeline", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    doc = build(a.events, a.timeline, Path(a.out).parent)
    for s in doc["segments"]:
        print(f"  cap {s['index']}: {s['t_start']:>6.2f}-{s['t_end']:>6.2f}s "
              f"{s['font_size']}px  {' | '.join(s['lines'])}")


if __name__ == "__main__":
    main()
