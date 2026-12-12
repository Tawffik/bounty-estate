#!/usr/bin/env python3
"""video-harness verifier: prove the capture is real, not that it installed."""
import json, subprocess, sys
from pathlib import Path

def sh(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    return r.returncode, r.stdout.strip(), r.stderr.strip()

def main():
    out = Path(sys.argv[1]).resolve()
    man = json.loads((out / "manifest.json").read_text())
    checks = []
    def add(name, ok, detail=""):
        checks.append({"check": name, "pass": bool(ok), "detail": detail})

    add("capture reported ok", man.get("ok"), man.get("error", ""))

    vid = out / "video" / "capture.webm"
    rc, dur, err = sh(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                       "-of", "default=nw=1:nk=1", str(vid)])
    try: d = float(dur)
    except Exception: d = 0.0
    add("video exists and has duration", vid.exists() and d > 0.5, "%.2fs" % d)

    frame = out / "frame-1.png"
    add("screenshot exists", frame.exists(), str(frame.stat().st_size) + " bytes" if frame.exists() else "missing")

    txt = ""
    if frame.exists():
        rc, o, e = sh(["tesseract", str(frame), "stdout"])
        txt = o
    add("tesseract read text off the frame", len(txt.strip()) > 10, txt.strip().replace("\n", " ")[:120])

    flows = out / "flows.mitm"
    n = 0
    if flows.exists() and flows.stat().st_size > 0:
        code = ("import sys\nfrom mitmproxy.io import FlowReader\n"
                "n=0\n"
                "with open(sys.argv[1],'rb') as f:\n"
                "    for fl in FlowReader(f).stream():\n"
                "        n+=1\n"
                "print(n)\n")
        rc, o, e = sh([sys.executable, "-c", code, str(flows)])
        n = int(o) if o.isdigit() else 0
    add("mitmproxy captured at least one flow", n >= 1, "%d flows, %d bytes" % (n, flows.stat().st_size if flows.exists() else 0))

    total = len(checks); passed = sum(c["pass"] for c in checks)
    for c in checks:
        print(("PASS  " if c["pass"] else "FAIL  ") + c["check"] + ("  [" + c["detail"] + "]" if c["detail"] else ""))
    print("\n%d/%d checks passed" % (passed, total))
    return 0 if passed == total else 1

if __name__ == "__main__":
    sys.exit(main())
