#!/usr/bin/env python3
"""zt_evidence - no filing without a proof.

Two rules, both of them things the estate claimed and did not check:

  1. A candidate folder under `programmes/*/findings/*` must carry a `PROOF.json`
     whose verdict is `proven` and a `VALIDATION.md` whose verdict is `survived`.
     A folder that has a CANDIDATE.md but no proof is a claim, not evidence.
  2. A queue row whose state is `ready` must be matched by a proven candidate
     folder in its own programme. `ahead.py` reads that row's text; this reads
     the folder behind it.

Why this is a gate and not a habit: on 2026-12-07 the estate held five candidate
folders and no PROOF.json anywhere, and four `ready` rows with nothing behind
them. A proof that nothing requires is a proof that does not exist.

Matching a row to a folder: the folder's PROOF.json `candidate` field, its folder
name, or a folder name starting with the row id, all case-insensitive, inside
`programmes/<programme>/findings/`.

Usage: python3 zt_evidence.py --repo . [--json]
Exit codes: 0 every candidate and every ready row is backed, 1 refused, 2 usage.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys

PROOF = "PROOF.json"
VALIDATION = "VALIDATION.md"
# A folder that says it is closed, submitted or gated is not claiming to be a filing
# candidate, so it is not asked for a proof. It is still printed, because a folder that
# silently disappears from a gate is a folder nobody looks at again.
EXEMPT = {"SUBMITTED.md": "submitted", "NOT-A-CANDIDATE.md": "closed, not a candidate", "GATED.md": "gated"}


def table_rows(text, first_cell):
    rows = []
    for line in text.splitlines():
        line = line.strip()
        if not line.startswith("|") or set(line) <= set("|-: "):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if cells and re.match(first_cell, cells[0]):
            rows.append(cells)
    return rows


def read(path):
    try:
        return open(path, encoding="utf-8", errors="replace").read()
    except OSError:
        return ""


def candidates(repo):
    out = []
    root = os.path.join(repo, "programmes")
    if not os.path.isdir(root):
        return out
    for slug in sorted(os.listdir(root)):
        findings = os.path.join(root, slug, "findings")
        if not os.path.isdir(findings):
            continue
        for name in sorted(os.listdir(findings)):
            d = os.path.join(findings, name)
            if not os.path.isdir(d):
                continue
            if os.path.isfile(os.path.join(d, "CANDIDATE.md")) or os.path.isfile(os.path.join(d, "PROOF-MANIFEST.json")):
                out.append((slug, name, d))
    return out


def verdict_of(path):
    try:
        return json.load(open(path, encoding="utf-8")).get("verdict")
    except Exception:                                             # noqa: BLE001
        return None


def validation_verdict(path):
    m = re.search(r"\*\*Verdict:\s*([a-z-]+)", read(path))
    return m.group(1) if m else None


def check_candidates(repo):
    failures, ok = [], []
    for slug, name, d in candidates(repo):
        rel = os.path.relpath(d, repo)
        exempt = next((why for f, why in EXEMPT.items() if os.path.isfile(os.path.join(d, f))), None)
        if exempt:
            note = ""
            for f in ("SUBMITTED.md", "GATED.md", "NOT-A-CANDIDATE.md"):
                p = os.path.join(d, f)
                if os.path.isfile(p):
                    note = (read(p).strip().splitlines() or [""])[0][:120]
                    break
            ok.append(f"exempt: {rel} - {exempt}" + (f" - {note}" if note else ""))
            continue
        pv = verdict_of(os.path.join(d, PROOF))
        vpath = os.path.join(d, VALIDATION)
        vv = validation_verdict(vpath) if os.path.isfile(vpath) else None
        if pv != "proven":
            failures.append(f"{rel}: no proven {PROOF} (verdict: {pv or 'no file'}) - a candidate folder "
                            f"is a claim until the proof gate has run on it")
            continue
        if vv != "survived":
            failures.append(f"{rel}: {PROOF} is proven but {VALIDATION} is missing or says "
                            f"{vv or 'nothing'} - the validator has not attacked the proof")
            continue
        ok.append(f"backed: {rel}")
    return failures, ok


def proven_folders(repo, slug):
    out = []
    findings = os.path.join(repo, "programmes", slug, "findings")
    if not os.path.isdir(findings):
        return out
    for name in sorted(os.listdir(findings)):
        d = os.path.join(findings, name)
        if not os.path.isdir(d):
            continue
        if verdict_of(os.path.join(d, PROOF)) != "proven":
            continue
        if validation_verdict(os.path.join(d, VALIDATION)) != "survived":
            continue
        try:
            cand = json.load(open(os.path.join(d, PROOF), encoding="utf-8")).get("candidate", "")
        except Exception:                                         # noqa: BLE001
            cand = ""
        out.append((name, cand))
    return out


def check_queue(repo):
    path = os.path.join(repo, "submissions", "_QUEUE.md")
    if not os.path.isfile(path):
        return ["submissions/_QUEUE.md is missing: a queue gate with no queue would pass on nothing"], []
    failures, ok = [], []
    for cells in table_rows(read(path), r"^[A-Z]{1,5}-?\d+$"):
        if len(cells) < 8:
            continue
        rid, programme, state = cells[0], cells[1], cells[7]
        if not state.lower().startswith("ready"):
            continue
        backed = [n for n, c in proven_folders(repo, programme)
                  if c.lower() == rid.lower() or n.lower() == rid.lower() or n.lower().startswith(rid.lower() + "-")]
        if not backed:
            failures.append(f"{programme}: row {rid} is `ready` with no proven candidate folder behind it "
                            f"(looked in programmes/{programme}/findings for PROOF.json + VALIDATION.md "
                            f"matching {rid!r})")
        else:
            ok.append(f"backed: {programme} row {rid} by {backed[0]}")
    return failures, ok


def main(argv):
    ap = argparse.ArgumentParser(prog="zt_evidence")
    ap.add_argument("--repo", required=True)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)

    cf, cok = check_candidates(a.repo)
    qf, qok = check_queue(a.repo)
    failures = cf + qf
    if a.json:
        print(json.dumps({"ok": not failures, "candidates_ok": cok, "queue_ok": qok,
                          "failures": failures}, indent=2))
    else:
        for line in cok + qok:
            print(line)
        for line in failures:
            print(f"::error::{line}", file=sys.stderr)
        print(f"zt-evidence/1  candidates backed {len(cok)}  ready rows backed {len(qok)}  refused {len(failures)}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
