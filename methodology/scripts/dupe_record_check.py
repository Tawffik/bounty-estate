#!/usr/bin/env python3
"""Refuse a candidate whose duplicate check is not recorded.

Reads every programmes/*/**/DUPECHECK.md, parses the `searched/where/when/returned` record blocks from
_shared/templates/DUPECHECK.md, and prints one row per candidate:

    candidate | blocks | sources | missing fields | verdict | ready

`ready` is YES only when the file has at least two complete blocks and a verdict line. Exit code 1 when any candidate
that has a REPORT.md beside it is not ready, so it can be wired into scripts/gate-loop.py unchanged.
"""
import os, re, sys

ROOT = os.environ.get("REPO", ".")
FIELDS = ("searched", "where", "when", "returned")
VERDICTS = ("clear", "duplicate", "known and fixed", "cannot tell")

def blocks(text):
    out, cur = [], {}
    for line in text.splitlines():
        m = re.match(r"^\s*(searched|where|when|returned)\s*:\s*(.*)$", line)
        if not m:
            continue
        k, v = m.group(1), m.group(2).strip()
        if k == "searched" and cur:
            out.append(cur); cur = {}
        cur[k] = v
    if cur:
        out.append(cur)
    return out

def main():
    rows, bad = [], 0
    for dirpath, _, files in os.walk(ROOT):
        if "DUPECHECK.md" not in files:
            continue
        p = os.path.join(dirpath, "DUPECHECK.md")
        text = open(p, encoding="utf-8", errors="replace").read()
        bl = blocks(text)
        complete = [b for b in bl if all(b.get(f) for f in FIELDS)]
        missing = sorted({f for b in bl for f in FIELDS if not b.get(f)})
        verdict = next((v for v in VERDICTS if re.search(r"verdict[^\n]*" + re.escape(v), text, re.I)), "none")
        ready = len(complete) >= 2 and verdict != "none"
        filed = os.path.exists(os.path.join(dirpath, "REPORT.md"))
        rows.append((os.path.relpath(p, ROOT), len(bl), len(complete), ",".join(missing) or "-", verdict, ready, filed))
        if filed and not ready:
            bad += 1
    print(f"{'candidate':70} {'blocks':>6} {'full':>4} {'missing':22} {'verdict':14} {'ready':5} filed")
    for r in sorted(rows):
        print(f"{r[0]:70} {r[1]:>6} {r[2]:>4} {r[3]:22} {r[4]:14} {'YES' if r[5] else 'no':5} {'yes' if r[6] else 'no'}")
    print(f"\n{len(rows)} candidate(s); {sum(1 for r in rows if r[5])} ready; {bad} with a REPORT.md and not ready")
    return 1 if bad else 0

if __name__ == "__main__":
    sys.exit(main())
