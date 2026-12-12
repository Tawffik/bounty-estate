"""Align the browser recording's timeline with the driver's wall clock.

Playwright starts writing video when the context is created, so the video's
t=0 is close to, but not exactly, the driver's session t=0. This finds the
first frame in the recording that differs from the opening frame (the first
page paint) and anchors it to the wall-clock time of the first navigation.

    python3 -m vh.align --events out/demo/events.jsonl --video out/demo/session.webm \
        --out out/demo/timeline.json
"""
import argparse
import json
import subprocess
from pathlib import Path

PROBE_FPS = 8
PW, PH = 64, 36
CHANGE_THRESHOLD = 4.0     # mean abs diff (0-255) vs the first frame
SUSTAIN = 2                # consecutive frames over the threshold


def ffprobe_json(path, entries):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-of", "json", "-show_entries", entries, str(path)],
        capture_output=True, text=True, check=True).stdout
    return json.loads(out)


def probe(path):
    j = ffprobe_json(path, "format=duration:stream=codec_name,width,height,avg_frame_rate,pix_fmt")
    st = (j.get("streams") or [{}])[0]
    return {
        "duration": float(j.get("format", {}).get("duration") or 0.0),
        "codec": st.get("codec_name"),
        "width": st.get("width"),
        "height": st.get("height"),
        "fps": st.get("avg_frame_rate"),
        "pix_fmt": st.get("pix_fmt"),
    }


def read_events(path):
    steps, session, slate = [], None, None
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        rec = json.loads(line)
        if rec.get("kind") == "step":
            steps.append(rec)
        elif rec.get("kind") == "session":
            session = rec
        elif rec.get("kind") == "slate":
            slate = rec
    return steps, session, slate


def find_slate_time(video, fps=PROBE_FPS):
    """Seconds into the video where the colour slate appears (#1f6feb)."""
    raw = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", str(video),
         "-vf", f"fps={fps},scale={PW}:{PH},format=rgb24",
         "-f", "rawvideo", "-"],
        capture_output=True, check=True).stdout
    n = PW * PH * 3
    frames = [raw[i:i + n] for i in range(0, len(raw) - n + 1, n)]
    px = PW * PH
    for i, f in enumerate(frames):
        r = sum(f[0::3]) / px
        g = sum(f[1::3]) / px
        b = sum(f[2::3]) / px
        if b > 120 and (b - r) > 60 and (b - g) > 40:
            return i / fps, len(frames)
    return None, len(frames)


def first_change_time(video, fps=PROBE_FPS):
    """Seconds into the video where the picture first changes. None if static."""
    raw = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", str(video),
         "-vf", f"fps={fps},scale={PW}:{PH},format=gray",
         "-f", "rawvideo", "-"],
        capture_output=True, check=True).stdout
    n = PW * PH
    frames = [raw[i:i + n] for i in range(0, len(raw) - n + 1, n)]
    if len(frames) < 2:
        return None, len(frames)
    base = frames[0]
    hits = 0
    for i, f in enumerate(frames[1:], start=1):
        diff = sum(abs(a - b) for a, b in zip(f, base)) / n
        if diff > CHANGE_THRESHOLD:
            hits += 1
            if hits >= SUSTAIN:
                return (i - SUSTAIN + 1) / fps, len(frames)
        else:
            hits = 0
    return None, len(frames)


def build(events_path, video, out_path, anchor_index=None):
    steps, session, slate = read_events(events_path)
    if session is None:
        raise SystemExit("events.jsonl has no session record")
    info = probe(video)
    warnings = []

    anchor = None
    if anchor_index is not None:
        anchor = next((s for s in steps if s["index"] == anchor_index), None)
    if anchor is None:
        anchor = next((s for s in steps if s["action"] == "goto"), steps[0] if steps else None)
    anchor_t = anchor["t_start"] if anchor else 0.0

    # Preferred anchor: the colour slate the driver paints as the very first frame.
    t_slate_video, nframes = find_slate_time(video)
    t_content, _ = first_change_time(video)
    if t_slate_video is not None and slate is not None:
        offset = round(t_slate_video - slate["t"], 3)
        anchor_kind = "slate"
    elif t_content is not None:
        offset = round(t_content - anchor_t, 3)
        anchor_kind = "first_change"
        warnings.append("slate not found; anchored on first frame change instead")
    else:
        offset = 0.0
        anchor_kind = "none"
        warnings.append("no frame change detected in the recording; offset assumed 0")

    # A negative offset is normal: the recording starts at the slate, which is
    # painted a second or two after the driver's session clock starts.
    if not (-15.0 <= offset <= 5.0):
        warnings.append(f"implausible offset {offset}s; check the recording")
        offset = 0.0
    if anchor_t + offset < 0:
        warnings.append(f"first step maps to {anchor_t + offset:.2f}s (before the video starts)")

    dur_delta = abs(info["duration"] - (session.get("duration_wall") or info["duration"]))
    if dur_delta > 1.5:
        warnings.append(f"video duration {info['duration']:.2f}s vs session "
                        f"{session.get('duration_wall'):.2f}s (delta {dur_delta:.2f}s)")

    timeline = {
        "video": str(video),
        "video_duration": round(info["duration"], 3),
        "video_info": info,
        "session_duration": session.get("duration_wall"),
        "session_start_wall": session.get("session_start_wall"),
        "offset": offset,
        "anchor": {"index": anchor["index"] if anchor else None,
                   "action": anchor["action"] if anchor else None,
                   "t_start": anchor_t},
        "anchor_kind": anchor_kind,
        "slate_video_t": t_slate_video,
        "slate_event_t": slate["t"] if slate else None,
        "first_change_t": t_content,
        "probe_frames": nframes,
        "warnings": warnings,
    }
    Path(out_path).write_text(json.dumps(timeline, indent=1), encoding="utf-8")
    return timeline


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--events", required=True)
    ap.add_argument("--video", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--anchor-index", type=int, default=None)
    a = ap.parse_args()
    tl = build(a.events, a.video, a.out, a.anchor_index)
    print(json.dumps({k: tl[k] for k in ("video_duration", "offset", "first_change_t", "warnings")},
                     indent=1))


if __name__ == "__main__":
    main()
