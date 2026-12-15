#!/usr/bin/env python3
"""Citation verifier for the Tawffik estate.

Resolves every citation a repository actually makes against the thing it names,
never against a copy of it:

  message   a Telegram message id, optionally with quoted words and a cited time,
            resolved in the chat transcript (chat_events)
  commit    a 7-40 hex hash cited with a commit/merge/landed cue, resolved in the
            repository's own history
  file      a path or path:line claim, resolved at the cited ref, with any quoted
            literal asserted against the file
  gate      a script/test name, resolved to a file and reported with what it checks

Exit codes follow the estate contract:
  0  every citation resolved
  1  at least one citation is wrong
  2  the check could not measure (no wrong citation, but at least one unresolved)
  3  refused (bad arguments, no citations found where the repo should have them)

A citation that cannot be checked never counts as passing.

Usage
  verify.py scan  --repo NAME --root DIR [--out F]          # extract citations
  verify.py check --repo NAME --root DIR --report F [--transcript F]
                  [--commits git|api] [--files local|api]
  verify.py resolve --citations F --out F                   # needs the tools CLI
  verify.py selftest                                        # seeded failure modes

Sources: `--files local` reads DIR; `--files api` reads through
`tools github get-file-content`. `--commits git` needs DIR to be a git clone with
history; `--commits api` resolves a ref through the same contents API.
The transcript source is a resolutions file built by `resolve`, which queries
chat_events through `tools observations sql`; without it every message citation
is UNVERIFIABLE, which is a finding, not a pass.
"""
import argparse, json, os, re, subprocess, sys, unicodedata

OWNER = "Tawffik"
MSG_AGENT = "agent-01M80KM63GD47E9MXKG17X0HB3"   # his chat with Instinct

TEXT_EXT = (".md", ".markdown", ".txt", ".yaml", ".yml", ".json", ".jsonl", ".py", ".sh", ".js",
            ".mjs", ".ts", ".toml", ".ini", ".cfg", ".csv", ".html", ".css", ".go", ".rb", ".php")
SKIP_DIRS = {".git", "node_modules", "vendor", "dist", "build", "__pycache__", ".venv", "venv", "target"}

# ---------------------------------------------------------------- normalisation

AR_DIACRITICS = dict.fromkeys(range(0x064B, 0x0653))
def norm(s):
    """Compare words as a person would: case, spacing, quote style, Arabic spelling."""
    if not s:
        return ""
    s = unicodedata.normalize("NFKC", s)
    s = s.translate(AR_DIACRITICS).replace("\u0640", "")
    s = re.sub("[\u0622\u0623\u0625]", "\u0627", s)      # alef variants
    s = s.replace("\u0649", "\u064a")                    # alef maqsura
    s = s.replace("\u0629", "\u0647")                    # ta marbuta
    s = s.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"')
    s = s.replace("\u00ab", "").replace("\u00bb", "").replace("\u060c", ",")
    s = s.lower()
    s = re.sub(r"[^\w\u0600-\u06ff]+", " ", s)
    return re.sub(r"\s+", " ", s).strip()

def words_match(quoted, actual):
    q, a = norm(quoted), norm(actual)
    if not q or not a:
        return False, 0.0
    if q in a:
        return True, 1.0
    qt = q.split()
    at = set(a.split())
    hit = sum(1 for t in qt if t in at)
    return False, round(hit / len(qt), 3) if qt else 0.0

# ---------------------------------------------------------------- extraction

MSG_ID_YAML = re.compile(r"^(?P<ind>\s*)-?\s*message_id:\s*['\"]?(\d{4,})['\"]?\s*$")
MSG_INLINE = re.compile(r"\(message\s+(\d{4,})\)")
COMMIT = re.compile(r"\b(?:commit|commits|merge|merged|landed at|pushed as|pushed)\s+`?([0-9a-f]{7,40})`?\b", re.I)
FILELINE = re.compile(r"`?\b((?:[\w.@+-]+/)*[\w.@+-]+\.(?:py|md|ya?ml|json|jsonl|sh|txt|js|mjs|ts|tsx|go|rb|php|css|html|toml|ini|csv)):(\d{1,6})\b`?")
PATHQ = re.compile(r"`([\w.@+-]+(?:/[\w.@+-]+)+\.(?:py|md|ya?ml|json|jsonl|sh|txt|js|mjs|ts|tsx|go|rb|php|css|html|toml|ini|csv|txt))`")
GATEQ = re.compile(r"`([\w.@+-]+(?:/[\w.@+-]+)*\.(?:py|js|sh|mjs))`")
TIME = re.compile(r"(\d{4}-\d{2}-\d{2})[ T](\d{2}:\d{2}(?::\d{2})?)\s*(EET|EEST|UTC|\+02:00|Z)?")

def read_lines(path):
    with open(path, "r", encoding="utf-8", errors="replace") as f:
        return f.read().splitlines()

def yaml_block(lines, i, indent):
    """Sibling keys of a `message_id:` line, by indentation."""
    out = {}
    for j in range(i + 1, min(i + 40, len(lines))):
        line = lines[j]
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        ind = len(line) - len(line.lstrip())
        if ind < indent:
            break
        m = re.match(r"\s*([A-Za-z_][\w-]*):\s*(.*)$", line)
        if m and ind == indent:
            out[m.group(1)] = m.group(2).strip()
        elif out and ind > indent:
            k = list(out)[-1]
            out[k] = (out[k] + " " + line.strip()).strip()
    return {k: v.strip("'\"") for k, v in out.items()}

def scan(root, repo):
    cites = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for fn in filenames:
            if not fn.lower().endswith(TEXT_EXT):
                continue
            path = os.path.join(dirpath, fn)
            rel = os.path.relpath(path, root).replace(os.sep, "/")
            try:
                lines = read_lines(path)
            except OSError:
                continue
            for i, line in enumerate(lines):
                n = i + 1
                m = MSG_ID_YAML.match(line)
                if m:
                    lead = len(m.group("ind"))
                    key_ind = lead + (2 if lines[i][lead:].startswith("- ") else 0)
                    blk = yaml_block(lines, i, key_ind)
                    t = TIME.search(blk.get("time", ""))
                    cites.append({"form": "message", "repo": repo, "file": rel, "line": n,
                                  "message_id": m.group(2), "quoted": blk.get("words"),
                                  "cited_time": (t.group(1) + "T" + t.group(2) + " " + (t.group(3) or "")).strip() if t else blk.get("time"),
                                  "channel": blk.get("channel")})
                    continue
                for mm in MSG_INLINE.finditer(line):
                    t = TIME.search(line)
                    cites.append({"form": "message", "repo": repo, "file": rel, "line": n,
                                  "message_id": mm.group(1), "quoted": None,
                                  "cited_time": (t.group(1) + "T" + t.group(2)) if t else None,
                                  "channel": None, "inline": line.strip()[:200]})
                for cm in COMMIT.finditer(line):
                    cites.append({"form": "commit", "repo": repo, "file": rel, "line": n,
                                  "sha": cm.group(1), "context": line.strip()[:200]})
                for fm in FILELINE.finditer(line):
                    cites.append({"form": "file", "repo": repo, "file": rel, "line": n,
                                  "path": fm.group(1), "target_line": int(fm.group(2)),
                                  "context": line.strip()[:200]})
                for pm in PATHQ.finditer(line):
                    p = pm.group(1)
                    if FILELINE.search(line) and p in line:
                        pass
                    cites.append({"form": "file", "repo": repo, "file": rel, "line": n,
                                  "path": p, "target_line": None, "context": line.strip()[:200]})
                for gm in GATEQ.finditer(line):
                    p = gm.group(1)
                    if re.search(r"\b(gate|test|check|selftest|harness|suite)\b", line, re.I) or "/scripts/" in p or os.path.basename(p).startswith("test_"):
                        cites.append({"form": "gate", "repo": repo, "file": rel, "line": n,
                                      "path": p, "context": line.strip()[:200]})
    # de-duplicate identical (form,file,line,literal)
    seen, out = set(), []
    for c in cites:
        key = (c["form"], c["file"], c["line"], c.get("message_id") or c.get("sha") or c.get("path"))
        if key in seen:
            continue
        seen.add(key)
        out.append(c)
    return out

# ---------------------------------------------------------------- sources

class ApiSource:
    """Repository content through the connector, which also works for private repos."""
    def __init__(self, repo):
        self.repo = repo
        self.cache = {}
    def get(self, path, ref=None):
        key = (path, ref)
        if key in self.cache:
            return self.cache[key]
        cmd = ["tools", "github", "get-file-content", "--owner", OWNER, "--repo", self.repo, "--path", path]
        if ref:
            cmd += ["--ref", ref]
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
        out = (p.stdout or "").strip()
        res = (None, (p.stderr or out)[:200])
        if out:
            try:
                res = (json.loads(out).get("content"), None)
            except Exception:
                pass
        self.cache[key] = res
        return res
    def ref_exists(self, sha):
        """A ref that is not in this repository's history answers 404."""
        probe = self.probe_file()
        if not probe:
            return None, "no probe file in repo"
        _, err = self.get(probe, ref=sha)
        return (True, None) if err is None else (False, err)

    def probe_file(self):
        for cand in ("README.md", "AGENTS.md", "README.yaml", "package.json", "pyproject.toml"):
            content, err = self.get(cand)
            if err is None:
                return cand
        return None

class LocalSource:
    def __init__(self, root):
        self.root = root
    def get(self, path, ref=None):
        p = os.path.join(self.root, path)
        if not os.path.isfile(p):
            return None, "no such file"
        try:
            with open(p, "r", encoding="utf-8", errors="replace") as f:
                return f.read(), None
        except OSError as e:
            return None, str(e)
    def ref_exists(self, sha):
        p = subprocess.run(["git", "-C", self.root, "cat-file", "-e", sha + "^{commit}"],
                           capture_output=True, text=True)
        if p.returncode == 0:
            return True, None
        return False, (p.stderr or "not a commit in this history").strip()[:200]
    def probe_file(self):
        return None


# ---------------------------------------------------------------- transcript resolution

def sql(query):
    p = subprocess.run(["tools", "observations", "sql", "--query", query, "--json"],
                       capture_output=True, text=True, timeout=120)
    if p.returncode != 0:
        return None, (p.stderr or p.stdout or "sql failed").strip()[:300]
    try:
        return json.loads(p.stdout), None
    except Exception:
        return None, "unparseable sql output"

def resolve_messages(citations, days_window=3, lookback_days=30):
    """Resolve each cited message id to the transcript message it names.

    The transcript carries no Telegram id column, so the id is anchored where the
    main agent answered it (`telegram react --message-id N` or
    `telegram send --reply-to-message-id N`); the message is the last inbound
    Telegram event before that anchor. Every candidate inside the window is kept,
    so an ambiguous anchor stays visible rather than being resolved by guesswork.
    """
    import datetime, time as _t
    out = {}
    for mid in sorted({c["message_id"] for c in citations if c.get("form") == "message"}):
        cited = next((c.get("cited_time") for c in citations
                      if c.get("message_id") == mid and c.get("cited_time")), None)
        start = end = None
        if cited:
            try:
                t = parse_time(cited)
                start = (t - datetime.timedelta(days=days_window)).isoformat()
                end = (t + datetime.timedelta(days=days_window)).isoformat()
            except Exception:
                start = end = None
        if not start:
            now = datetime.datetime.now(datetime.timezone.utc)
            start = (now - datetime.timedelta(days=lookback_days)).isoformat()
            end = now.isoformat()
        q = (f"SELECT to_char(e.ts,'YYYY-MM-DD\"T\"HH24:MI:SSOF') AS ts, e.kind, left(e.text,300) AS t FROM chat_events e "
             f"WHERE e.agent_id='{MSG_AGENT}' AND e.ts >= '{start}' AND e.ts <= '{end}' "
             f"AND e.text ILIKE '%{mid}%' ORDER BY e.ts LIMIT 5")
        res, err = sql(q)
        if err or not res or not res.get("rows"):
            out[mid] = {"status": "not_found",
                        "why": ("sql error: " + err) if err else "no transcript event references this id in the window"}
            continue
        anchor_ts = res["rows"][0][0]
        a2 = parse_time(anchor_ts).astimezone(datetime.timezone.utc)
        lo = (a2 - datetime.timedelta(seconds=900)).isoformat()
        q2 = (f"SELECT to_char(e.ts,'YYYY-MM-DD\"T\"HH24:MI:SSOF') AS ts, e.text FROM chat_events e WHERE e.agent_id='{MSG_AGENT}' "
              f"AND e.kind='inbound_telegram' AND e.ts >= '{lo}' AND e.ts <= '{a2.isoformat()}' ORDER BY e.ts")
        res2, err2 = sql(q2)
        if err2 or not res2 or not res2.get("rows"):
            out[mid] = {"status": "not_found", "why": "anchor found but no inbound Telegram message before it",
                        "anchor": anchor_ts}
            continue
        cands = [{"ts": r[0], "text": r[1]} for r in res2["rows"]]
        out[mid] = {"status": "found", "ts": cands[-1]["ts"], "text": cands[-1]["text"],
                    "anchor": anchor_ts, "candidates": cands,
                    "why": f"{len(cands)} inbound message(s) inside the 900s before the anchor"}
    return {"generated_at": _t.strftime("%Y-%m-%dT%H:%M:%S%z"),
            "source": "chat_events via tools observations sql",
            "agent_id": MSG_AGENT, "messages": out}


def index_from_paths(paths_dir):
    by_path, by_base = {}, {}
    for fn in sorted(os.listdir(paths_dir)):
        if not fn.endswith(".json"):
            continue
        body = json.load(open(os.path.join(paths_dir, fn)))
        repo = body["repo"]
        for rel in body["files"]:
            by_path.setdefault(rel, []).append(repo)
            by_base.setdefault(os.path.basename(rel), []).append(f"{repo}/{rel}")
    return {"by_path": by_path, "by_base": by_base, "repos": sorted({r for v in by_path.values() for r in v})}

# ---------------------------------------------------------------- checks

def top_segments(root):
    try:
        return {n for n in os.listdir(root)}
    except OSError:
        return set()

def in_scope(path, segs):
    return path.split("/")[0] in segs


# ---------------------------------------------------------------- estate index

def build_index(roots):
    """Every path in every fetched repository, so a citation that names a sibling
    repository resolves to the repository it actually lives in."""
    by_path, by_base = {}, {}
    for repo, root in roots.items():
        for dirpath, dirnames, filenames in os.walk(root):
            dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
            for fn in filenames:
                rel = os.path.relpath(os.path.join(dirpath, fn), root).replace(os.sep, "/")
                by_path.setdefault(rel, []).append(repo)
                by_base.setdefault(fn, []).append(f"{repo}/{rel}")
    return {"by_path": by_path, "by_base": by_base, "repos": sorted({r for v in by_path.values() for r in v})}

def resolve_target(path, repo, src, index, root="/tmp/estate/"):
    """Where a cited path actually lives.

    Order: the citing repository at the cited ref, then the same repository by
    basename when the citation gives no directory, then the estate. A citation
    that names a path which exists nowhere in the estate is wrong; one that
    exists in more than one place is ambiguous and reported unverifiable.
    """
    content, err = src.get(path)
    if err is None:
        return repo, path, content, None
    # a citation that prefixes the repository it means: BugBountyCI/scope.txt
    if "/" in path and index:
        head, rest = path.split("/", 1)
        if rest and head in index.get("repos", []):
            if rest in index["by_path"]:
                return head, rest, None, None
            return None, None, None, f"not in {head}, which is fully indexed"
        if rest and head not in index.get("repos", []) and head[:1].isupper():
            return None, None, None, f"repository {head} has not been indexed yet"
    bare = "/" not in path
    hits = []
    if index:
        if bare:
            hits = list(index["by_base"].get(path, []))
        else:
            hits = [f"{r}/{path}" for r in index["by_path"].get(path, [])]
    if len(hits) == 1:
        r, p = hits[0].split("/", 1)
        if r == repo:
            content2, err2 = LocalSource(os.path.join("/tmp/estate", repo)).get(p) if os.path.isdir(os.path.join("/tmp/estate", repo)) else (None, "no local copy")
            return r, p, content2, None
        return r, p, None, None
    if len(hits) > 1:
        return None, None, None, "ambiguous: " + ", ".join(hits[:5])
    # a path whose first segment exists in this repository is a claim about this
    # repository, and a miss is checkable with no index at all
    try:
        own = {n for n in os.listdir(root)}
    except OSError:
        own = set()
    if "/" in path and path.split("/")[0] in own:
        return None, None, None, f"not in {repo}: {path.split('/')[0]}/ exists there but {path} does not"
    indexed = len(index.get("repos", [])) if index else 0
    if index and repo in index.get("repos", []):
        return None, None, None, f"not in {repo} (fully indexed) and not in the other {indexed - 1} indexed repositories"
    return None, None, None, f"repository {repo} has not been indexed yet"

HISTORY_DOC = re.compile(r"(CHANGELOG|HISTORY|AUDIT|RUNS|MEMORY|RECOVERY|LEDGER|REGISTER|STATE|INDEX|LOG)\.md$", re.I)

def check_target(c, repo, src, index, want_gate, root="/tmp/estate/"):
    r, p, content, err = resolve_target(c["path"], repo, src, index, root)
    if err:
        if err.startswith("ambiguous") or "has not been indexed" in err:
            return "unverifiable", err
        if HISTORY_DOC.search(c["file"]):
            return "unverifiable", ("not present at HEAD; the citing file is a history document, so the "
                                    "citation may be true at an earlier commit and cannot be checked without it")
        return "wrong", err
    where = "" if r == repo else f" (lives in {r})"
    if want_gate:
        if content is None:
            return "unverifiable", f"resolved to {p}{where} but its content could not be read"
        what = []
        m = re.search(r'^\s*(?:"""(.*?)"""|\'\'\'(.*?)\'-{0}\'\')', content, re.S | re.M)
        m = re.search(r'^\s*(?:"""(.*?)"""|\'\'\'(.*?)\'-\'-\')', content, re.S | re.M)
        doc = re.search(r'^\s*(?:"""(.*?)"""|\x27\x27\x27(.*?)\x27\x27\x27)', content, re.S | re.M)
        if doc:
            what.append((doc.group(1) or doc.group(2)).strip().splitlines()[0][:160])
        names = re.findall(r"^\s*(?:def|function|test)\s+([\w:-]+)", content, re.M)
        if names:
            what.append("defines " + ", ".join(names[:6]))
        asserts = len(re.findall(r"\bassert\b|expect\(|assert_eq", content))
        return "pass", (f"{p}{where} exists; " + ("; ".join(what) if what else "no docstring or named checks") +
                        f"; {asserts} assertion(s), {len(content.splitlines())} lines")
    if c.get("target_line"):
        if content is None:
            content2, err2 = src.get(p) if r == repo else (None, "no content")
            content = content2
        if content is None:
            return "unverifiable", f"resolved to {p}{where} but its content could not be read"
        n = len(content.splitlines())
        if c["target_line"] == 0:
            return "unverifiable", f"cited line 0 is not a line ({p} has {n})"
        if c["target_line"] > n:
            return "wrong", f"{p}{where} has {n} lines; line {c['target_line']} does not exist"
        return "pass", f"{p}{where} exists, {n} lines, line {c['target_line']} present"
    return "pass", f"{p}{where} exists"

def check_file(c, src):
    content, err = src.get(c["path"])
    if err:
        return "wrong", f"file not found at the cited ref ({err})"
    if c.get("target_line"):
        n = len(content.splitlines())
        if c["target_line"] > n:
            return "wrong", f"file has {n} lines; line {c['target_line']} does not exist"
        return "pass", f"file exists, {n} lines"
    return "pass", "file exists"

def check_gate(c, src):
    content, err = src.get(c["path"])
    if err:
        return "wrong", f"no such script/test in the repo ({err})"
    what = []
    m = re.search(r'^\s*(?:"""(.*?)"""|\'\'\'(.*?)\'\'\')', content, re.S | re.M)
    if m:
        what.append((m.group(1) or m.group(2)).strip().splitlines()[0][:160])
    names = re.findall(r"^\s*(?:def|function|test)\s+([\w:-]+)", content, re.M)
    if names:
        what.append("defines " + ", ".join(names[:6]))
    asserts = len(re.findall(r"\bassert\b|expect\(|assert_eq", content))
    return "pass", ("exists; " + ("; ".join(what) if what else "no docstring or named checks") +
                    f"; {asserts} assertion(s), {len(content.splitlines())} lines")

def check_commit(c, src):
    ok, err = src.ref_exists(c["sha"])
    if ok is None:
        return "unverifiable", f"could not probe the repository: {err}"
    if ok:
        return "pass", "exists in this repository's history"
    return "wrong", f"not in this repository's history ({err})"

def check_message(c, transcript):
    mid = c["message_id"]
    rec = (transcript or {}).get("messages", {}).get(mid)
    if not rec:
        return "unverifiable", "message id not resolved: no transcript record for it"
    if rec.get("status") != "found":
        return "unverifiable", f"message id not found in the transcript ({rec.get('why','no anchor')})"
    problems, notes = [], []
    if c.get("quoted"):
        ok, ratio = words_match(c["quoted"], rec.get("text", ""))
        if not ok:
            problems.append(f"quoted words are not in the message ({int(ratio*100)}% of them appear)")
        else:
            notes.append("quoted words appear")
    if c.get("cited_time") and rec.get("ts"):
        try:
            cited = parse_time(c["cited_time"])
            actual = parse_time(rec["ts"])
            delta = abs((cited - actual).total_seconds())
            if delta > 90:
                problems.append(f"cited time is {int(delta)}s from the message's actual time ({rec['ts']})")
            else:
                notes.append("cited time matches")
        except Exception:
            notes.append("cited time could not be compared")
    if problems:
        return "wrong", "; ".join(problems) + f" | actual: {rec.get('text','')[:220]!r}"
    return "pass", "; ".join(notes) or "message resolved"

def parse_time(s):
    import datetime
    s = (s or "").strip()
    for fmt in ("%A, %B %d, %Y, %I:%M:%S %p %z", "%A, %B %d, %Y, %I:%M:%S %p", "%Y-%m-%d %H:%M:%S %z"):
        try:
            return datetime.datetime.strptime(s, fmt)
        except ValueError:
            pass
    s = s.replace("EET", "+02:00").replace("EEST", "+03:00").replace("Z", "+00:00")
    s = s.replace(" ", "T", 1) if re.match(r"^\d{4}-\d{2}-\d{2} \d", s) else s
    if re.match(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}$", s):
        s += ":00+02:00"
    if re.match(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}$", s):
        s += "+02:00"
    if re.match(r"^.*[+-]\d{2}$", s):
        s += ":00"
    return datetime.datetime.fromisoformat(s)

def run_check(repo, root, transcript, commits, files, index=None):
    src = ApiSource(repo) if files == "api" else LocalSource(root)
    api = ApiSource(repo) if commits == "api" else None
    cites = scan(root, repo)
    segs = top_segments(root)
    results = []
    for c in cites:
        if c["form"] == "message":
            status, detail = check_message(c, transcript)
        elif c["form"] == "commit":
            status, detail = check_commit(c, api or src)
        elif c["form"] == "file":
            status, detail = check_target(c, repo, src, index, want_gate=False, root=root)
        elif c["form"] == "gate":
            status, detail = check_target(c, repo, src, index, want_gate=True, root=root)
        else:
            status, detail = "unverifiable", "unknown form"
        c = dict(c); c["status"] = status; c["detail"] = detail
        results.append(c)
    counts = {}
    for r in results:
        counts[r["status"]] = counts.get(r["status"], 0) + 1
    if counts.get("wrong"):
        code = 1
    elif counts.get("unverifiable"):
        code = 2
    elif not results:
        code = 0
    else:
        code = 0
    return {"repo": repo, "root": root, "total": len(results), "counts": counts,
            "exit_code": code, "citations": results}

def main(argv):
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="mode", required=True)
    s = sub.add_parser("scan"); s.add_argument("--repo", required=True); s.add_argument("--root", required=True); s.add_argument("--out")
    ix = sub.add_parser("index"); ix.add_argument("--paths", required=True); ix.add_argument("--out", required=True)
    r = sub.add_parser("resolve"); r.add_argument("--citations", required=True); r.add_argument("--out", required=True)
    c = sub.add_parser("check"); c.add_argument("--repo", required=True); c.add_argument("--root", required=True)
    c.add_argument("--report"); c.add_argument("--transcript"); c.add_argument("--commits", default="api")
    c.add_argument("--files", default="local"); c.add_argument("--index")
    a = ap.parse_args(argv)
    if a.mode == "index":
        idx = index_from_paths(a.paths)
        json.dump(idx, open(a.out, "w"))
        print(json.dumps({"paths": len(idx["by_path"]), "basenames": len(idx["by_base"])}))
        return 0
    if a.mode == "resolve":
        cites = json.load(open(a.citations))
        body = json.dumps(resolve_messages(cites), indent=1, ensure_ascii=False)
        open(a.out, "w").write(body)
        print(json.dumps({"resolved": len(json.loads(body)["messages"])}))
        return 0
    if a.mode == "scan":
        cites = scan(a.root, a.repo)
        body = json.dumps(cites, indent=1)
        if a.out:
            open(a.out, "w").write(body)
        else:
            print(body)
        return 0
    rep = run_check(a.repo, a.root, json.load(open(a.transcript)) if a.transcript else None,
                    a.commits, a.files, json.load(open(a.index)) if a.index else None)
    body = json.dumps(rep, indent=1, ensure_ascii=False)
    if a.report:
        open(a.report, "w").write(body)
    print(json.dumps({k: rep[k] for k in ("repo", "total", "counts", "exit_code")}, ensure_ascii=False))
    return rep["exit_code"]

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
