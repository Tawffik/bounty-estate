#!/usr/bin/env python3
"""Seeded tests: the verifier must fail correctly before it is believed.

Each case plants one failure mode in a fixture repository and asserts both the
verdict for that citation and the process exit code:

  words   a message id that resolves, whose quoted words are not in the message
  hash    a commit hash that is not in the repository's history
  file    a file:line that does not exist
  gate    a script/test name the repository does not contain
  blind   a citation whose source cannot be reached -> UNVERIFIABLE, never a pass
  clean   a citation set that resolves -> exit 0
"""
import json, os, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
VERIFY = os.path.join(HERE, "verify.py")
FAILS = []

def sh(cmd, cwd):
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, check=True).stdout.strip()

def build_repo(root):
    os.makedirs(os.path.join(root, "scripts"), exist_ok=True)
    os.makedirs(os.path.join(root, "docs"), exist_ok=True)
    with open(os.path.join(root, "scripts", "real-gate.py"), "w") as f:
        f.write('"""Gate: refuses a record whose evidence field is empty."""\n\ndef check(rec):\n    assert rec.get("evidence"), "evidence missing"\n    return True\n')
    with open(os.path.join(root, "docs", "real.md"), "w") as f:
        f.write("# real\n\nline two\nline three\n")
    sh(["git", "init", "-q", "-b", "main"], root)
    sh(["git", "config", "user.email", "t@example.com"], root)
    sh(["git", "config", "user.name", "test"], root)
    sh(["git", "add", "-A"], root)
    sh(["git", "commit", "-qm", "seed"], root)
    return sh(["git", "rev-parse", "HEAD"], root)

def write(path, body):
    with open(path, "w", encoding="utf-8") as f:
        f.write(body)

def run(repo_root, transcript, tag):
    rep = os.path.join(repo_root, "..", f"report-{tag}.json")
    cmd = [sys.executable, VERIFY, "check", "--repo", "fixture", "--root", repo_root,
           "--report", rep, "--files", "local", "--commits", "git"]
    if transcript:
        cmd += ["--transcript", transcript]
    p = subprocess.run(cmd, capture_output=True, text=True)
    body = json.load(open(rep)) if os.path.exists(rep) else None
    return p.returncode, body

def expect(tag, got, want, note=""):
    ok = got == want
    print(("PASS " if ok else "FAIL ") + f"{tag}: exit {got} (wanted {want}) {note}")
    if not ok:
        FAILS.append(tag)

def by_form(rep, form):
    return [c for c in rep["citations"] if c["form"] == form]

def main():
    tmp = tempfile.mkdtemp(prefix="cvtest-")
    repo = os.path.join(tmp, "repo")
    os.makedirs(repo)
    good_sha = build_repo(repo)

    # --- the four seeded failure modes, planted together
    write(os.path.join(repo, "RECORD.md"), f"""# seeded record

## 1. words that are not in the message
standing_authorisation:
  channel: Telegram
  message_id: '999001'
  time: 2026-12-15 12:25 EET
  words: do not concern yourself with how the report gets submitted, I can submit it another way
  scope: a standing authorisation

## 2. a hash that does not exist
the write landed as commit deadbeefcafe in this repository.

## 3. a file that does not exist
see `docs/missing.md:12` for the evidence.

## 4. a gate that does not exist
the run is gated by `scripts/missing-gate.py`.
""")
    tpath = os.path.join(tmp, "transcript.json")
    write(tpath, json.dumps({"messages": {"999001": {
        "status": "found", "ts": "2026-12-15T12:25:13+02:00",
        "text": "ايوه طيب مستني مني اي ولا هو كلام وخلاص",
        "candidates": [{"ts": "2026-12-15T12:25:13+02:00", "text": "ايوه طيب مستني مني اي ولا هو كلام وخلاص"}]}}}, ensure_ascii=False))
    code, rep = run(repo, tpath, "seeded")
    expect("seeded", code, 1)
    if rep:
        st = {c["form"]: c["status"] for c in rep["citations"]}
        expect("seeded/message", st.get("message"), "wrong")
        expect("seeded/commit", st.get("commit"), "wrong")
        expect("seeded/file", st.get("file"), "wrong")
        expect("seeded/gate", st.get("gate"), "wrong")

    # --- unreachable source: a message id with no transcript record
    write(os.path.join(repo, "RECORD.md"), """# blind record

message_id: '999404'
time: 2026-12-15 09:00 EET
words: something he never said
""")
    code, rep = run(repo, tpath, "blind")
    expect("blind", code, 2)
    if rep:
        expect("blind/message", by_form(rep, "message")[0]["status"], "unverifiable")
    code2, _ = run(repo, None, "blind-no-transcript")
    expect("blind-no-transcript", code2, 2)

    # --- clean set: everything resolves
    write(os.path.join(repo, "RECORD.md"), f"""# clean record

message_id: '999001'
time: 2026-12-15 12:25 EET
words: ايوه طيب مستني مني اي ولا هو كلام وخلاص
note: landed as commit {good_sha}
evidence: `docs/real.md:2`
gate: `scripts/real-gate.py`
""")
    code, rep = run(repo, tpath, "clean")
    expect("clean", code, 0)
    if rep:
        print("  clean verdicts:", {c["form"]: c["status"] for c in rep["citations"]})
    print()
    if FAILS:
        print(f"{len(FAILS)} seeded expectation(s) failed: {', '.join(FAILS)}")
        return 1
    print("all seeded failure modes fail correctly")
    shutil.rmtree(tmp, ignore_errors=True)
    return 0

if __name__ == "__main__":
    sys.exit(main())
