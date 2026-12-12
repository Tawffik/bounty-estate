#!/usr/bin/env python3
"""recon-gate - the refusal is a check, not a habit.

Reds a recon output directory when:
  R1 a PATHS.tsv row is not 5 fields (host, path, tool, source, status) - provenance is not optional
  R2 a row's tool is not one of the lane's tools - an unattributed path cannot be reproduced
  R3 a row's host is refused by the scope gate - the fuzz lane must never be handed an out-of-scope host
  R4 a FUZZ-TARGETS.txt URL is refused by the scope gate
  R5 no dated run page (YYYY-MM-DD-<source>.md) exists - an undated run is not a record

  python3 recon_gate.py --slug cloudinary --paths out/cloudinary/PATHS.tsv \
      --fuzz out/cloudinary/FUZZ-TARGETS.txt --recon-dir out/cloudinary/recon \
      --scope-md scope/cloudinary-scope.md --authority scope/authoritative_scope.yaml
  python3 recon_gate.py --prove ...    # the refusals first: a gate nobody has seen refuse is a claim
"""
from __future__ import annotations
import argparse, os, re, shutil, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scope_gate import Gate

TOOLS = {"subfinder", "crt", "certspotter", "gau", "waybackurls", "cdx", "httpx", "katana", "jsminer"}
PAGE = re.compile(r"^\d{4}-\d{2}-\d{2}-[a-z0-9-]+\.md$")


def judge(gate, paths_file, fuzz_file, recon_dir):
    red = []
    if not os.path.exists(paths_file):
        return ["R0 no PATHS.tsv at %s" % paths_file]
    for i, line in enumerate(open(paths_file), 1):
        if i == 1 and line.startswith("host\t"):
            continue
        f = line.rstrip("\n").split("\t")
        if len(f) != 5 or not all(x.strip() for x in f[:4]):
            red.append("R1 line %d is not 5 non-empty fields: %r" % (i, line[:80]))
            continue
        host, path, tool, _source, _status = f
        if tool not in TOOLS:
            red.append("R2 line %d tool %r is not a lane tool" % (i, tool))
        ok, reason, _b, _p = gate.admit("https://%s%s" % (host, path))
        if not ok:
            red.append("R3 line %d host %s refused: %s" % (i, host, reason))
    if fuzz_file and os.path.exists(fuzz_file):
        for i, line in enumerate(open(fuzz_file), 1):
            u = line.strip()
            if not u:
                continue
            ok, reason, _b, _p = gate.admit(u)
            if not ok:
                red.append("R4 FUZZ-TARGETS line %d %s refused: %s" % (i, u, reason))
    if not os.path.isdir(recon_dir) or not any(PAGE.match(n) for n in os.listdir(recon_dir)):
        red.append("R5 no dated run page in %s" % recon_dir)
    return red


def prove(gate):
    ok = 0
    tmp = tempfile.mkdtemp(prefix="recon-gate-prove-")
    good = os.path.join(tmp, "good")
    os.makedirs(os.path.join(good, "recon"))
    open(os.path.join(good, "recon", "2026-12-10-katana.md"), "w").write("# page\n")
    open(os.path.join(good, "PATHS.tsv"), "w").write("host\tpath\ttool\tsource\tstatus\napi.cloudinary.com\t/\thttpx\tprobe\t403\n")
    open(os.path.join(good, "FUZZ-TARGETS.txt"), "w").write("https://cloudinary.com/console\n")
    cases = [
        ("clean output is accepted", [], judge(gate, os.path.join(good, "PATHS.tsv"), os.path.join(good, "FUZZ-TARGETS.txt"), os.path.join(good, "recon"))),
        ("a row with no provenance is refused", ["R1"],
         judge(gate, _plant(tmp, "noprov", "api.cloudinary.com\t/\n"), "", os.path.join(good, "recon"))),
        ("a tool outside the lane is refused", ["R2"],
         judge(gate, _plant(tmp, "badtool", "api.cloudinary.com\t/\tmanual\tprobe\t200\n"), "", os.path.join(good, "recon"))),
        ("an out-of-scope host is refused", ["R3"],
         judge(gate, _plant(tmp, "oos", "support.cloudinary.com\t/\thttpx\tprobe\t200\n"), "", os.path.join(good, "recon"))),
        ("an undated run page is refused", ["R5"],
         judge(gate, os.path.join(good, "PATHS.tsv"), "", tmp)),
    ]
    for label, want, got in cases:
        passed = all(w in " ".join(got) for w in want) if want else not got
        ok += passed
        print("%s  %s%s" % ("PASS" if passed else "FAIL", label,
                            "" if passed else "  got: %s" % (got[:2],)))
    shutil.rmtree(tmp, ignore_errors=True)
    return 0 if ok == len(cases) else 1


def _plant(tmp, name, body):
    d = os.path.join(tmp, name)
    os.makedirs(d, exist_ok=True)
    p = os.path.join(d, "PATHS.tsv")
    open(p, "w").write("host\tpath\ttool\tsource\tstatus\n" + body)
    return p


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--slug", required=True)
    ap.add_argument("--scope-md", required=True)
    ap.add_argument("--authority", default="")
    ap.add_argument("--paths", default="")
    ap.add_argument("--fuzz", default="")
    ap.add_argument("--recon-dir", default="")
    ap.add_argument("--prove", action="store_true")
    a = ap.parse_args(argv)
    gate = Gate(a.slug, a.scope_md, a.authority)
    if a.prove:
        return prove(gate)
    red = judge(gate, a.paths, a.fuzz, a.recon_dir)
    for r in red:
        print("recon-gate/1  RED  %s" % r)
    print("recon-gate/1  %s  %d refusal(s)" % ("RED" if red else "CLEAN", len(red)))
    return 1 if red else 0


if __name__ == "__main__":
    sys.exit(main())
