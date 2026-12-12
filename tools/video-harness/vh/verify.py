"""Verifier: an independent check that the burned-in captions are really there.

It never trusts the compositor. It reads the produced mp4, pulls a real frame at
each caption boundary, finds the ink with pixel statistics, and OCRs it with
tesseract. A caption that is missing, clipped, too small or unreadable fails the
run with a non-zero exit code and a loud report.

    python3 -m vh.verify --video out/demo/demo.mp4 --captions out/demo/captions.json \
        --out out/demo/verify

Checks per caption segment (3 frames: start+0.25s, middle, end-0.25s):
    present     enough ink in the caption band
    inside      ink does not touch any frame edge (nothing clipped or overflowing)
    legible     glyph height and WCAG contrast of text against the band
    text        tesseract reads back the caption words
    clock       a running timestamp is visible
Plus one pass over the whole file: h264 / yuv420p / >=1080p, clean decode, both
panes non-blank, and the picture actually moves.
"""
import argparse
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image, ImageOps

from . import config as C

MIN_INK_PX = 700
EDGE_MARGIN = 8            # ink must stay this far from the left/right/bottom edge
MIN_GLYPH_H = 26           # px, tallest ink run: a 44px caption gives ~33
MIN_CONTRAST = 4.5         # WCAG AA for normal text
WORD_COVERAGE = 0.85
MIN_RATIO = 0.60
BAND_SCAN_H = 220          # bottom slice of the frame that we analyse


# ---------------------------------------------------------------- helpers
def ffprobe(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-of", "json", "-show_entries",
         "format=duration,size,format_name:stream=codec_name,profile,width,height,pix_fmt,avg_frame_rate",
         str(path)],
        capture_output=True, text=True)
    if out.returncode != 0:
        raise SystemExit("ffprobe failed: " + out.stderr[-2000:])
    j = json.loads(out.stdout)
    st = (j.get("streams") or [{}])[0]
    return {"duration": float(j["format"].get("duration") or 0), "size": int(j["format"].get("size") or 0),
            "format": j["format"].get("format_name"), **st}


def grab(video, t, path):
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{max(0.0, t):.3f}",
                    "-i", str(video), "-frames:v", "1", str(path)],
                   check=True, capture_output=True)
    return Image.open(path).convert("RGB")


def ocr(img):
    """OCR a dark-background image with light text."""
    g = img.convert("L").point(lambda v: 0 if v < 110 else 255)   # text -> white
    g = ImageOps.invert(g)                                        # text -> black on white
    g = g.resize((g.width * 2, g.height * 2), Image.LANCZOS)
    with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as tf:
        g.save(tf.name)
        r = subprocess.run(["tesseract", tf.name, "stdout", "--psm", "6", "-l", "eng"],
                           capture_output=True, text=True)
    Path(tf.name).unlink(missing_ok=True)
    return (r.stdout or "").strip()


def norm_words(s):
    return re.findall(r"[a-z0-9]+", s.lower())


def coverage(expected, got):
    """Fraction of expected words (len>=3) that OCR found."""
    import difflib
    exp = [w for w in norm_words(expected) if len(w) >= 3]
    gotw = set(norm_words(got))
    if not exp:
        return 1.0, []
    hit, miss = 0, []
    for w in exp:
        if w in gotw or any(difflib.SequenceMatcher(None, w, g).ratio() > 0.86 for g in gotw):
            hit += 1
        else:
            miss.append(w)
    return hit / len(exp), miss


def similarity(a, b):
    import difflib
    return difflib.SequenceMatcher(None, " ".join(norm_words(a)), " ".join(norm_words(b))).ratio()


def wcag_contrast(l1, l2):
    a, b = sorted((l1 / 255.0, l2 / 255.0), reverse=True)

    def lin(c):
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4

    return (lin(a) + 0.05) / (lin(b) + 0.05)


def ink_analysis(img):
    """Find text ink in the caption band. Returns a stats dict."""
    W, H = img.size
    y0 = H - BAND_SCAN_H
    band = np.asarray(img.crop((0, y0, W, H)).convert("L")).astype(np.int16)
    bg = float(np.median(band))
    mask = band > 110
    n = int(mask.sum())
    rows = mask.sum(axis=1)
    cols = mask.sum(axis=0)
    runs, run = [], 0
    for v in rows:
        if v > 0:
            run += 1
        elif run:
            runs.append(run)
            run = 0
    if run:
        runs.append(run)
    stats = {"bg_luma": round(bg, 1), "ink_px": n, "line_runs": runs,
             "max_glyph_h": max(runs) if runs else 0}
    if n:
        ys, xs = np.nonzero(mask)
        stats["bbox"] = {"x0": int(xs.min()), "x1": int(xs.max()),
                         "y0": int(ys.min()) + y0, "y1": int(ys.max()) + y0}
        stats["text_luma"] = round(float(band[mask].mean()), 1)
        stats["contrast"] = round(wcag_contrast(stats["text_luma"], bg), 2)
    else:
        stats["bbox"] = None
    stats["band_y0"] = y0
    return stats


# ---------------------------------------------------------------- checks
def verify(video, captions_path, out_dir):
    video = Path(video)
    out_dir = Path(out_dir)
    frames_dir = out_dir / "frames"
    frames_dir.mkdir(parents=True, exist_ok=True)

    doc = json.loads(Path(captions_path).read_text(encoding="utf-8"))
    segs = doc["segments"]
    expected_D = float(doc["video_duration"])
    results, failures = [], []

    def check(name, ok, detail):
        results.append({"check": name, "ok": bool(ok), "detail": detail})
        if not ok:
            failures.append(f"{name}: {detail}")
        print(f"  [{'PASS' if ok else 'FAIL'}] {name}: {detail}", flush=True)
        return ok

    # ---- container -----------------------------------------------------
    info = ffprobe(video)
    check("codec", info.get("codec_name") == "h264", f"codec={info.get('codec_name')}")
    check("pix_fmt", info.get("pix_fmt") == "yuv420p", f"pix_fmt={info.get('pix_fmt')}")
    check("resolution", (info.get("width") or 0) >= 1920 and (info.get("height") or 0) >= 1080,
          f"{info.get('width')}x{info.get('height')} (need >=1920x1080)")
    check("duration", abs(info["duration"] - expected_D) <= 0.6,
          f"{info['duration']:.2f}s vs expected {expected_D:.2f}s")
    dec = subprocess.run(["ffmpeg", "-v", "error", "-i", str(video), "-f", "null", "-"],
                         capture_output=True, text=True)
    check("decodes_clean", dec.returncode == 0 and not dec.stderr.strip(),
          "full decode without errors" if dec.returncode == 0 else dec.stderr[-300:])

    # ---- per caption segment -------------------------------------------
    samples = []
    for s in segs:
        mid = (s["t_start"] + s["t_end"]) / 2
        for tag, t in (("start", s["t_start"] + 0.25), ("mid", mid), ("end", s["t_end"] - 0.25)):
            t = min(max(t, 0.0), max(0.0, info["duration"] - 0.06))
            samples.append((s, tag, t))

    for s, tag, t in samples:
        name = f"cap{s['index']}.{tag}@{t:.2f}s"
        png = frames_dir / f"cap{s['index']:02d}_{tag}_{t:.2f}.png"
        img = grab(video, t, png)
        st = ink_analysis(img)
        bbox = st["bbox"]

        ok_present = check(f"{name}.present", st["ink_px"] >= MIN_INK_PX,
                           f"ink={st['ink_px']}px in bottom {BAND_SCAN_H}px")
        if not ok_present:
            continue

        inside = (bbox["x0"] >= EDGE_MARGIN and bbox["x1"] <= img.width - EDGE_MARGIN
                  and bbox["y1"] <= img.height - 6 and bbox["y0"] >= st["band_y0"] - 2)
        check(f"{name}.inside", inside,
              f"bbox x{bbox['x0']}-{bbox['x1']} y{bbox['y0']}-{bbox['y1']} "
              f"in {img.width}x{img.height}")

        check(f"{name}.legible", st["max_glyph_h"] >= MIN_GLYPH_H and st["contrast"] >= MIN_CONTRAST,
              f"glyph_h={st['max_glyph_h']}px contrast={st['contrast']}:1")

        band = img.crop((0, st["band_y0"], img.width, img.height))
        text = ocr(band)
        cov, miss = coverage(s["caption"], text)
        ratio = similarity(s["caption"], text)
        check(f"{name}.text", cov >= WORD_COVERAGE and ratio >= MIN_RATIO,
              f"word_coverage={cov:.2f} ratio={ratio:.2f}" + (f" missing={miss}" if miss else "")
              + f" | ocr={text[:160]!r}")

        # the burned clock reads MM:SS.t; the last time-like token is the clock
        stamps = re.findall(r"(\d{1,3}):(\d{2})(?:\.(\d))?", text)
        if stamps:
            mins, secs, tenth = stamps[-1]
            shown = int(mins) * 60 + int(secs) + (float("0." + tenth) if tenth else 0.0)
            drift = abs(shown - t)
            check(f"{name}.clock", drift <= 2.0,
                  f"timestamp {mins}:{secs}" + (f".{tenth}" if tenth else "")
                  + f" vs frame at {t:.2f}s (drift {drift:.1f}s)")
        else:
            check(f"{name}.clock", False, f"no timestamp visible in band (ocr={text[-40:]!r})")

    # ---- panes and motion ---------------------------------------------
    mid_t = info["duration"] / 2
    f_mid = np.asarray(grab(video, mid_t, frames_dir / "pane_mid.png").convert("L")).astype(float)
    main = f_mid[C.PANE_Y:C.PANE_Y + C.PANE_H, C.MAIN_X:C.MAIN_X + C.MAIN_W]
    term = f_mid[C.PANE_Y:C.PANE_Y + C.PANE_H, C.TERM_X:C.TERM_X + C.TERM_W]
    check("pane_main", main.std() > 10, f"main pane stddev={main.std():.1f}")
    check("pane_secondary", term.std() > 8, f"secondary pane stddev={term.std():.1f}")

    a = np.asarray(grab(video, 1.0, frames_dir / "motion_a.png").convert("L")).astype(float)
    b = np.asarray(grab(video, max(1.5, info["duration"] - 1.0), frames_dir / "motion_b.png").convert("L")).astype(float)
    diff = float(np.abs(a - b).mean())
    check("motion", diff > 0.5, f"frame difference over the clip={diff:.2f}")

    report = {
        "video": str(video),
        "captions": str(captions_path),
        "passed": not failures,
        "checks_total": len(results),
        "checks_failed": len(failures),
        "failures": failures,
        "segments": len(segs),
        "frames_dir": str(frames_dir),
        "results": results,
    }
    (out_dir / "verify.json").write_text(json.dumps(report, indent=1), encoding="utf-8")
    return report


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--video", required=True)
    ap.add_argument("--captions", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--as-evidence", action="store_true",
                    help="refuse to certify a self-test output as evidence")
    a = ap.parse_args()
    marker = Path(a.out).parent / "SELF-TEST.txt"
    if a.as_evidence and marker.exists():
        print("REFUSED: this output is a self-test, not evidence.")
        print("  marker: " + str(marker))
        print("  A self-test proves the instrument. A PoC proves a bug.")
        print("  See _shared/EVIDENCE-STANDARD.md. Record against a live target instead.")
        sys.exit(2)
    rep = verify(a.video, a.captions, a.out)
    print()
    if rep["passed"]:
        print(f"VERIFIED: {rep['checks_total']} checks passed on {rep['segments']} captions")
    else:
        print(f"VERIFICATION FAILED: {rep['checks_failed']} of {rep['checks_total']} checks")
        for f in rep["failures"]:
            print("  ! " + f)
        sys.exit(1)


if __name__ == "__main__":
    main()

