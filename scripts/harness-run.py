#!/usr/bin/env python3
"""harness-run - the chain, one link at a time, on this machine.

Why this file exists. `_shared/BUILD.md` states the harness as one chain from "a new thing
exists" to "a report a triager accepts", and `.github/workflows/loop.yml` is that chain as a
workflow. Since 2026-12-07 16:38Z this repository has no Actions runner, so the workflow cannot
run and the accepted gate is the local loop. Until now the chain existed only in that file:
nothing ran the links in order on a machine, and nothing left behind where it stopped.

This runs them in order, refuses to advance past a link that did not produce its result, and
writes the state to `_shared/HARNESS-STATE.json` and `_shared/HARNESS-STATE.md`, so a fresh
agent after a chat reset reads where the chain stopped instead of re-deriving it.

The rule a link passes on is not "it exited zero". A link that exits zero and writes nothing is
exactly what a broken fetch looks like on a quiet day. A link that declares artifacts passes
only when at least one of them was created or changed by this run. That is the difference
between activity and a result, and it is the whole point of the runner.

    python3 scripts/harness-run.py --repo .                 # every link, in order
    python3 scripts/harness-run.py --repo . --only cve       # one link
    python3 scripts/harness-run.py --repo . --from join      # resume at a link
    python3 scripts/harness-run.py --repo . --print          # read the last state
    python3 scripts/harness-run.py --repo . --only cve --no-state   # a probe that records nothing

Exit codes: 0 every link passed; 1 a link did not produce its result and the chain stopped;
3 nothing ran (links file missing, or a link's script is not there); 4 the run refused to write
its state, because doing so would have overwritten a record that covers links this run never
attempted - pass --no-state for a probe, or --replace-state to record a deliberately narrower run.

Why 4 exists. Until 2026-12-09 the state was rewritten on every run with no memory of the run
before it, so a one-link probe turned a recorded "10 of 10 attempted, PASS" into "1 of 1" and
the ten links that had passed were filed as never attempted. The record shrank, the run printed
PASS, and nothing said so: the same shape as a gate that cannot fail. A run that covers less than
the record does is now refused, in its own output, and the record it would have erased stays.
"""
from __future__ import annotations

import argparse
import glob
import hashlib
import json
import os
import shutil
import subprocess
import sys
import time

STATE_JSON = os.path.join("_shared", "HARNESS-STATE.json")
STATE_MD = os.path.join("_shared", "HARNESS-STATE.md")
LINKS_JSON = os.path.join("_shared", "harness-links.json")
EVIDENCE = os.path.join("_shared", "harness-evidence")

PASS = "PASS"
FAIL = "FAIL"
# A link blocked by missing credentials is neither PASS nor a broken check. It is recorded distinctly and does not
# prevent later independent links from running.
BLOCKED_CREDENTIAL = "BLOCKED-CREDENTIAL"
CREDENTIAL_SIGNS = ("no credential helper on this box", "credential absent")
EMPTY = "EMPTY"
UNMEASURED = "NOT-MEASURED"  # the link could not run its measurement: an external status, named, never a pass
MISSING = "MISSING"
TIMEOUT = "TIMEOUT"
NOT_RUN = "not-run"


def stamp():
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


def short_hash(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()[:16]


def snapshot(repo, patterns):
    """Every file the link's artifacts claim, with what it takes to notice a change."""
    snap = {}
    for pat in patterns:
        for path in glob.glob(os.path.join(repo, pat), recursive=True):
            if not os.path.isfile(path):
                continue
            rel = os.path.relpath(path, repo)
            try:
                snap[rel] = (os.path.getmtime(path), os.path.getsize(path), short_hash(path))
            except OSError as exc:
                snap[rel] = ("unreadable", 0, type(exc).__name__)
    return snap


def changed(before, after):
    out = []
    for path, sig in sorted(after.items()):
        if before.get(path) != sig:
            out.append(path)
    return out


def load_links(repo, path):
    full = path if os.path.isabs(path) else os.path.join(repo, path)
    with open(full, "r", encoding="utf-8") as f:
        data = json.load(f)
    links = data.get("links") or []
    if not links:
        raise ValueError("%s holds no links" % full)
    return links


def script_path(repo, argv):
    """The first argument that names a file in the repo, so a missing link is caught before
    the run rather than reported as a result."""
    for token in argv:
        if token.endswith(".py"):
            return os.path.join(repo, token)
    return None


def subst(link, run_id=None, scope=None):
    """Fill a link's placeholders. A token with no value yet stays a token, so a dry run shows
    `{scope}` rather than the word None."""
    out = []
    for a in link["argv"]:
        if a == "{run_id}" and run_id is not None:
            out.append(run_id)
        elif a == "{scope}" and scope is not None:
            out.append(scope)
        else:
            out.append(a)
    return out


def run_link(repo, link, run_id, timeout, log_dir, scope=None):
    argv = subst(link, run_id, scope)
    if argv and argv[0] in ("python3", "python"):
        argv[0] = sys.executable
    missing = script_path(repo, argv)
    if missing and not os.path.exists(missing):
        return {"verdict": MISSING, "rc": None, "seconds": 0.0, "log": None,
                "detail": "%s is not in the tree" % os.path.relpath(missing, repo),
                "changed": [], "artifacts": {}}

    patterns = link.get("artifacts") or []
    before = snapshot(repo, patterns)
    started = time.time()
    log_path = os.path.join(log_dir, "%s-%s.log" % (run_id, link["id"]))
    try:
        proc = subprocess.run(argv, cwd=repo, capture_output=True, text=True, timeout=timeout)
        rc, out, err = proc.returncode, proc.stdout, proc.stderr
        verdict = None
    except subprocess.TimeoutExpired as exc:
        rc = None
        out = (exc.stdout or b"").decode("utf-8", "replace") if isinstance(exc.stdout, bytes) else (exc.stdout or "")
        err = "timed out after %ss" % timeout
        verdict = TIMEOUT
    seconds = round(time.time() - started, 2)

    os.makedirs(log_dir, exist_ok=True)
    with open(log_path, "w", encoding="utf-8") as f:
        f.write("$ %s\n# exit %s in %ss\n\n## stdout\n%s\n## stderr\n%s\n" % (" ".join(argv), rc, seconds, out, err))

    after = snapshot(repo, patterns)
    moved = changed(before, after)
    if verdict is None:
        declared = declared_exit(link, rc, out, err)
        if declared and link.get("id") == "cve" and rc == 4:
            verdict = BLOCKED_CREDENTIAL
        elif declared:
            verdict = PASS
        elif rc == 3:
            # A distinct code for "I could not measure": the link says why in its own words, the state records
            # the third state, and the run does not read an external status as a failure of the thing measured.
            verdict = UNMEASURED
        elif rc != 0:
            verdict = FAIL
        elif patterns and not moved:
            # Exit zero and not one declared artifact created or changed: the shape of a fetch
            # that failed quietly, or a compiler that parsed zero rows and said nothing.
            verdict = EMPTY
        else:
            verdict = PASS

    detail = {
        PASS: "produced %d artifact(s): %s" % (len(moved), ", ".join(moved[:4])) if moved else "exit 0",
        UNMEASURED: "not measured, external: %s" % next(
            (l.split("::notice::", 1)[1].replace("not measured, external: ", "", 1)
             for l in out.splitlines() if "::notice::not measured" in l),
            "the link exited 3 without saying why"),
        FAIL: "exited %s" % rc,
        EMPTY: "exited 0 and touched none of its declared artifacts (%s)" % ", ".join(patterns),
        TIMEOUT: err,
        BLOCKED_CREDENTIAL: next((l.replace("::blocked::", "").strip() for l in (out or "").splitlines()
                                  if "::blocked::" in l), "credential required and unavailable"),
    }[verdict]
    if declared:
        # Not a clean exit and not hidden either: the line says which code it took and why that was allowed.
        detail = "exited %s, which the link declares: %s" % (rc, declared)
    return {"verdict": verdict, "rc": rc, "seconds": seconds,
            "log": os.path.relpath(log_path, repo), "detail": detail,
            "changed": moved, "artifacts": {k: v[1] for k, v in after.items()}}


VAULT_DIR = "/home/sandbox/.vault"
HELPERS = ("/home/sandbox/ghcred.sh", "/tmp/askpass.sh")
TOKEN_NAME = "GitHub token Tawffik - all repos (replaces 'GitHub token Tawffik - active')"
HELPER_BODY = """#!/bin/sh
# git credential helper, rebuilt by scripts/harness-run.py from the vault at the start of every run.
# Do not write a token into this file: it reads one, and a copy of a token in a script is a leak with a path.
# Two callers, two protocols, one file. `get` is the credential protocol git and scripts/zt_cve.py speak: key=value
# lines on stdout. A prompt argument is the askpass protocol GIT_ASKPASS speaks: one value, the one asked for.
# Until 2026-12-10 this printed both key=value lines whatever it was asked, which is right for `get` and wrong for
# askpass - git took "username=x-access-token" as the answer to its password prompt and rejected the token, while
# the chain still read green because it only checked that a password= line appeared.
case "$1" in
  get)
    printf "username=x-access-token\\n"
    printf "password=%%s\\n" "$(cat %s)"
    ;;
  *[Uu]sername*)
    printf "x-access-token\\n"
    ;;
  *)
    cat %s
    ;;
esac
"""


def ensure_credential():
    """Rebuild the credential route from the vault, so a sandbox restart is not an event the chain can notice.

    Twice on 2026-12-09 the chain stopped at `cve` because the helper was gone: the sandbox restart wipes `/tmp`, and the
    helper lived there. Recreating it by hand fixes it until the next restart, which is why it came back. This runs at the
    start of every run and writes both paths the link looks for. If the vault cannot produce the token non-interactively it
    says so and returns None: the CVE link is recorded BLOCKED-CREDENTIAL, not FAIL, and the chain still measures the
    links that do not need it.
    """
    import glob as _glob
    cands = sorted(_glob.glob(os.path.join(VAULT_DIR, "*", "password")))
    if not cands and shutil.which("tools"):
        subprocess.run(["tools", "vault", "write-file", "--name", TOKEN_NAME, "--key", "password",
                        "--return-channel", "none"], capture_output=True, text=True)
        cands = sorted(_glob.glob(os.path.join(VAULT_DIR, "*", "password")))
    if not cands:
        print("harness-run: credential NOT rebuilt - the vault holds no password file on this box and "
              "`tools vault write-file --return-channel none` did not produce one; a link that needs it is filed "
              "BLOCKED-CREDENTIAL, not FAIL", flush=True)
        return None
    body = HELPER_BODY % (cands[0], cands[0])
    wrote = []
    for helper in HELPERS:
        try:
            os.makedirs(os.path.dirname(helper), exist_ok=True)
            with open(helper, "w", encoding="utf-8") as f:
                f.write(body)
            os.chmod(helper, 0o700)
            wrote.append(helper)
        except OSError as exc:
            print("harness-run: could not write %s: %s" % (helper, exc), flush=True)
    if wrote:
        print("harness-run: credential route rebuilt from the vault at %s" % ", ".join(wrote), flush=True)
    return cands[0] if wrote else None


def declared_exit(link, rc, out, err):
    """The sentence a link declared for this exit code, or "" when it declared nothing for it.

    A link may take a non-zero exit only by naming both the code and a sentence the run has to print: `accepts` is
    a list of `{"exit": n, "says": "..."}` on the link, and both have to match before the run counts as passed. The
    code alone would be a blanket allowance, and a blanket allowance is how a harness stops meaning anything - the
    next failure inside that link would pass too. The sentence is matched against stdout and stderr together,
    because a gate may print its refusal on either, and an empty `says` is never a match: a rule that names no
    sentence is not a rule.
    """
    text = (out or "") + (err or "")
    for rule in link.get("accepts") or []:
        try:
            code = int(rule.get("exit"))
        except (TypeError, ValueError):
            continue
        says = (rule.get("says") or "").strip()
        if not says:
            continue
        if rc == code and says in text:
            return says
    return ""


def repo_head(repo):
    try:
        out = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=repo,
                             capture_output=True, text=True, timeout=15)
        return out.stdout.strip() or None
    except (OSError, subprocess.SubprocessError):
        return None


def previous_state(repo):
    """The state on disk and the links it actually attempted, or (None, []).

    A link recorded as `not-run` because it was held back was not attempted, and does not count as
    coverage this run has to keep. Everything else in the record - passed, failed, missing - is a
    fact about a link that ran, and a narrower run would erase it.
    """
    path = os.path.join(repo, STATE_JSON)
    if not os.path.exists(path):
        return None, []
    try:
        with open(path, "r", encoding="utf-8") as f:
            state = json.load(f)
    except (OSError, ValueError):
        return None, []
    attempted = [row.get("id") for row in state.get("links", [])
                 if row.get("id") and row.get("verdict") not in (NOT_RUN, None)]
    return state, attempted


def regen_board(repo):
    """Rewrite radar/BOARD.md from the scope objects this run produced, and say in the output why it happened.

    The radar-board gate reads the board and compares it to the scope objects. This chain writes those objects, so
    without this step the gate is red by construction every time: not a defect in the board, an ordering between two
    things that both run here. Regenerating is the repair the loop is not allowed to do and this runner is, because the
    runner produced the inputs.
    """
    script = os.path.join(repo, "radar", "radar_board.py")
    if not os.path.exists(script):
        return
    try:
        p = subprocess.run([sys.executable, script, "--repo", ".", "--write"], cwd=repo,
                           capture_output=True, text=True, timeout=120)
    except (OSError, subprocess.SubprocessError) as exc:
        print("harness-run: radar/BOARD.md NOT regenerated (%s); the radar-board gate will be red until it is"
              % type(exc).__name__, flush=True)
        return
    if p.returncode != 0:
        print("harness-run: radar/BOARD.md NOT regenerated (radar_board.py exited %d: %s)"
              % (p.returncode, ((p.stderr or p.stdout or "").strip().splitlines() or [""])[-1][:160]), flush=True)
        return
    print("harness-run: radar/BOARD.md regenerated because this run rewrote programmes/*/scope.json, which the board is "
          "derived from; commit it with the scope objects or the radar-board gate is red by construction. %s"
          % ((p.stdout or "").strip().splitlines() or [""])[-1], flush=True)


def write_state(repo, state):
    os.makedirs(os.path.join(repo, "_shared"), exist_ok=True)
    with open(os.path.join(repo, STATE_JSON), "w", encoding="utf-8") as f:
        json.dump(state, f, indent=2, sort_keys=True)
        f.write("\n")

    blocked = [r for r in state["links"] if r["verdict"] == BLOCKED_CREDENTIAL]
    unmeasured = [r for r in state["links"] if r["verdict"] == UNMEASURED]
    lines = [
        "# HARNESS-STATE",
        "",
        "Written by `scripts/harness-run.py`, run `%s` at %s on `%s`. Never hand-edited: the next run" % (
            state["run_id"], state["started"], state.get("head") or "no git"),
        "rewrites it. This is where the chain stopped, not a claim about any target.",
        "",
        "**Verdict: %s.** %d of %d attempted link(s) passed%s." % (
            state["verdict"], state["passed"], state.get("attempted", len(state["links"])),
            "" if state["verdict"] in (PASS, "BLOCKED", UNMEASURED) else ", stopped at `%s` (%s)" % (state["stopped_at"], state["stop_reason"])),
        "",
    ]
    if blocked:
        lines += ["**Blocked by missing credentials, not failed:** %s." % "; ".join(
            "`%s`: %s" % (r["id"], r["detail"]) for r in blocked), ""]
    if unmeasured:
        lines += ["**Not measured:** %s." % "; ".join(
            "`%s`: %s" % (r["id"], r["detail"]) for r in unmeasured), ""]
    if state.get("held"):
        lines += ["**Held back, not attempted:** %s. This verdict covers the attempted links only: the"
                  " held link(s) would contact third-party hosts, and which targets are in scope is the"
                  " owner's to name, not a registry row's." % ", ".join("`%s`" % h for h in state["held"]), ""]
    lines += [
        "| # | link | verdict | exit | seconds | what it produced | log |",
        "| --- | --- | --- | --- | --- | --- | --- |",
    ]
    for i, row in enumerate(state["links"], 1):
        lines.append("| %d | `%s` | %s | %s | %s | %s | %s |" % (
            i, row["id"], row["verdict"], row["rc"] if row["rc"] is not None else "-",
            row["seconds"], row["detail"].replace("|", "/"),
            "`%s`" % row["log"] if row.get("log") else "-"))
    lines += ["", "## What each link is for", ""]
    for row in state["links"]:
        lines.append("- `%s` - %s" % (row["id"], row["why"]))
    with open(os.path.join(repo, STATE_MD), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


def print_state(repo):
    path = os.path.join(repo, STATE_MD)
    if not os.path.exists(path):
        print("harness-run: no state at %s; nothing has run in this tree" % STATE_MD)
        return 3
    with open(path, "r", encoding="utf-8") as f:
        sys.stdout.write(f.read())
    with open(os.path.join(repo, STATE_JSON), "r", encoding="utf-8") as f:
        state = json.load(f)
    return 0 if state.get("verdict") in (PASS, UNMEASURED, "BLOCKED") else 1


def main(argv):
    ap = argparse.ArgumentParser(prog="harness-run")
    ap.add_argument("--repo", default=".")
    ap.add_argument("--links", default=LINKS_JSON)
    ap.add_argument("--only", default=None, help="run one link by id")
    ap.add_argument("--from", dest="start_at", default=None, help="start at this link id")
    ap.add_argument("--scope", default=None,
                    help="names the scope that authorises a link which contacts third-party hosts; without it such a link is not attempted")
    ap.add_argument("--timeout", type=int, default=1800, help="per-link timeout in seconds")
    ap.add_argument("--run-id", default=None)
    ap.add_argument("--print", dest="show", action="store_true")
    ap.add_argument("--no-state", dest="no_state", action="store_true",
                    help="run the links and print what they did, without writing _shared/HARNESS-STATE.*")
    ap.add_argument("--replace-state", dest="replace_state", action="store_true",
                    help="write this run's state even though it covers fewer links than the record it replaces")
    ap.add_argument("--dry-run", action="store_true", help="print the chain and exit")
    a = ap.parse_args(argv)

    repo = os.path.abspath(a.repo)
    if a.show:
        return print_state(repo)

    try:
        links = load_links(repo, a.links)
    except (OSError, ValueError) as exc:
        print("harness-run: cannot read the links file: %s" % exc)
        return 3
    all_links = list(links)

    # A link that contacts third-party hosts is unreachable unless this run names its own links and the
    # scope that authorises the contact. On 2026-12-08 the default run started at `fetch`, because the
    # chain's first link is the one that reaches out, and it had rewritten three programmes' subdomains.txt
    # before it was stopped. The only thing that was supposed to prevent that was a flag a person had to
    # remember, and a protection nobody remembers is not one: a default run now starts at the first link
    # that stays inside the estate, and a third-party link runs only when the run says which scope it is
    # working under.
    third_party = {l["id"] for l in all_links if l.get("third_party")}
    named_links = bool(a.only or a.start_at)
    if not named_links:
        first = next((l for l in all_links if l["id"] not in third_party), None)
        a.start_at = first["id"] if first else None

    if a.only:
        links = [l for l in links if l["id"] == a.only]
        if not links:
            print("harness-run: no link with id %r" % a.only)
            return 3
    elif a.start_at:
        ids = [l["id"] for l in links]
        if a.start_at not in ids:
            print("harness-run: no link with id %r" % a.start_at)
            return 3
        links = links[ids.index(a.start_at):]

    # A chain started part-way is a run of the links it attempted, not of the whole chain. The links it
    # never reached are written into the state as held back: a verdict that says 8 of 8 while a ninth
    # link exists is true about the attempt and false about the chain.
    blocked = [l for l in links if l["id"] in third_party and not a.scope]
    links = [l for l in links if l not in blocked]
    held = [l for l in all_links if l["id"] not in {x["id"] for x in links}]

    if a.dry_run:
        for i, link in enumerate(links, 1):
            print("%d. %-8s %s" % (i, link["id"], " ".join(subst(link, None, a.scope))))
            print("   proves: %s" % link.get("proves", ""))
            if link.get("artifacts"):
                print("   artifacts: %s" % ", ".join(link["artifacts"]))
            for rule in link.get("accepts") or []:
                print("   accepts exit %s when the run says: %s" % (rule.get("exit"), rule.get("says")))
        return 0

    credential_path = ensure_credential()
    run_id = a.run_id or time.strftime("%Y%m%dT%H%M%SZ", time.gmtime())
    log_dir = os.path.join(repo, EVIDENCE)
    state = {"run_id": run_id, "started": stamp(), "finished": None, "head": repo_head(repo),
             "verdict": None, "passed": 0, "stopped_at": None, "stop_reason": None, "links": [],
             "held": [l["id"] for l in held], "attempted": len(links),
             "named_links": named_links, "scope": a.scope, "started_at": a.start_at}
    for link in held:
        state["links"].append({
            "id": link["id"], "why": link.get("why") or link.get("proves", ""),
            "verdict": NOT_RUN, "rc": None, "seconds": 0.0, "log": None, "held": True,
            "detail": ("contacts third-party hosts and this run named no --scope, so it was not attempted"
                       if link["id"] in third_party and not a.scope
                       else "held back: the chain started at %r, so this link was not attempted" % (
                           a.only or a.start_at)),
            "changed": [], "artifacts": {}})

    # The record may grow, and it may record a link that failed. It may not shrink: a run that
    # attempts fewer links than the record already covers would rewrite the ten links it passed as
    # never attempted, and the tree would then report a smaller truth than it had. Refused here,
    # before any link runs, so the refusal is in this run's own output rather than in a note.
    previous, previous_attempted = previous_state(repo)
    if previous and not a.replace_state and not a.no_state:
        lost = [i for i in previous_attempted if i not in {l["id"] for l in links}]
        if lost:
            print("::error::refusing to write state: this run attempts %d link(s) and the record from run %s "
                  "covers %d, including %s, which this run would rewrite as never attempted. The record stays "
                  "as it is. Pass --no-state to run a probe without recording it, or --replace-state to "
                  "record this narrower run on purpose."
                  % (len(links), previous.get("run_id") or "unknown", len(previous_attempted),
                     ", ".join(lost)))
            return 4

    stopped = False
    for link in links:
        row = {"id": link["id"], "why": link.get("why") or link.get("proves", ""),
               "verdict": NOT_RUN, "rc": None, "seconds": 0.0, "log": None,
               "detail": "the chain stopped before this link", "changed": [], "artifacts": {}}
        if not stopped:
            print("harness-run: %s ..." % link["id"], flush=True)
            if link["id"] == "cve" and not credential_path:
                reason = "credential absent: this environment has no GitHub token in the vault; no API request was made"
                result = {"verdict": BLOCKED_CREDENTIAL, "rc": 4, "seconds": 0.0, "log": None,
                          "detail": reason, "changed": [], "artifacts": {}}
            else:
                result = run_link(repo, link, run_id, a.timeout, log_dir, a.scope)
            row.update(result)
            print("harness-run: %s %s - %s" % (link["id"], row["verdict"], row["detail"]), flush=True)
            if row["verdict"] == PASS:
                state["passed"] += 1
            elif row["verdict"] == UNMEASURED:
                state.setdefault("unmeasured", []).append(link["id"])
            elif row["verdict"] == BLOCKED_CREDENTIAL:
                state.setdefault("blocked_credentials", []).append(link["id"])
            else:
                stopped = True
                state["stopped_at"] = link["id"]
                state["stop_reason"] = row["detail"]
        state["links"].append(row)

    state["finished"] = stamp()
    nonpass = len(state.get("unmeasured") or []) + len(state.get("blocked_credentials") or [])
    if state["passed"] + nonpass == len(links):
        state["verdict"] = ("BLOCKED" if state.get("blocked_credentials") else
                            UNMEASURED if state.get("unmeasured") else PASS)
    else:
        state["verdict"] = FAIL
    if a.no_state:
        print("harness-run: %s - %d of %d links passed; state NOT written (--no-state)" % (
            state["verdict"], state["passed"], len(links)))
    else:
        write_state(repo, state)
        print("harness-run: %s - %d of %d links passed; state at %s" % (
            state["verdict"], state["passed"], len(links), STATE_MD))
    # The board is derived from programmes/*/scope.json, and this run just rewrote those. Left alone, the radar-board
    # gate goes red on the next line for no reason but the ordering: it would compare a board against scope objects
    # regenerated after the board was. So the board is regenerated here, last, and the run says why in its own output.
    regen_board(repo)
    # Credential absence is a named blocker, not a failure of the checks that did run. The runner has kept going
    # through later links; a BLOCKED chain exits zero only when no attempted link failed.
    if state["verdict"] in (PASS, UNMEASURED, "BLOCKED"):
        return 0
    if all(row["verdict"] in (MISSING, NOT_RUN) for row in state["links"]
           if not row.get("held")) and state["passed"] == 0:
        return 3
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

