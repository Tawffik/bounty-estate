#!/usr/bin/env python3
"""Seeded-case proof for the code-review instrument.

Every fixture carries lines tagged `planted:<class>`. A tool is MEASURED only
when it reports a finding on a planted line (recall) and reports nothing on the
paired clean file (false positives). A tool that has not caught a planted
defect is UNMEASURED, not installed.

    python3 prove.py              # fast tools
    python3 prove.py --slow       # adds codeql and joern
    python3 prove.py --json       # machine-readable
"""
import glob, json, os, re, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
BIN = "/downloads/cr/bin"
PHP = f"{BIN}/php/php"
PHPCS = "/downloads/cr/phpcs/vendor/bin/phpcs"
GITLEAKS = f"{BIN}/gitleaks"
TRUFFLEHOG = f"{BIN}/trufflehog"
OSV = f"{BIN}/osv-v1"
CODEQL = f"{BIN}/codeql/codeql"
JOERN = f"{BIN}/joern-cli/joern"
JOERN_PARSE = f"{BIN}/joern-cli/joern-parse"
NJS_RULES = "/home/sandbox/.local/lib/python3.10/site-packages/njsscan/rules/semantic_grep"
ENV = dict(os.environ)
ENV["PATH"] = ENV.get("PATH", "") + ":/home/sandbox/.local/bin"
ENV["JAVA_HOME"] = f"{BIN}/jdk"
ENV["PATH"] = f"{BIN}/jdk/bin:" + ENV["PATH"]

TAG = re.compile(r"planted:([a-z0-9-]+)")

def defects(root):
    out = {}
    for dirpath, _, files in os.walk(root):
        for f in files:
            p = os.path.join(dirpath, f)
            try:
                lines = open(p, encoding="utf-8", errors="replace").read().splitlines()
            except OSError:
                continue
            for i, line in enumerate(lines, 1):
                for m in TAG.finditer(line):
                    out.setdefault(os.path.basename(p), []).append((i, m.group(1)))
    return out

def sh(cmd, timeout=300):
    return subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, env=ENV, cwd=HERE)

# ---------------------------------------------------------------- adapters
def a_semgrep(cfg, path):
    def run():
        r = sh(["semgrep", "--config", cfg, "--json", "--quiet", "--metrics", "off", path], 300)
        d = json.loads(r.stdout or "{}")
        return [(x["path"], x["start"]["line"], x["check_id"]) for x in d.get("results", [])]
    return run

def a_phpcs(path):
    def run():
        r = sh([PHP, PHPCS, "--standard=WordPress", "--extensions=php", "-q",
                "--report=json", path])
        try:
            d = json.loads(r.stdout)
        except json.JSONDecodeError:
            return []
        sec = ("WordPress.Security.", "WordPress.DB.")
        return [(f, m["line"], m["source"]) for f, v in d.get("files", {}).items()
                for m in v.get("messages", []) if m["source"].startswith(sec)]
    return run

def a_bandit(path):
    def run():
        r = sh(["bandit", "-f", "json", "-q", "-r", path], 180)
        d = json.loads(r.stdout or "{}")
        return [(x["filename"], x["line_number"], x["test_id"]) for x in d.get("results", [])
                if x.get("issue_severity") in ("MEDIUM", "HIGH")]
    return run

def a_njsscan(path):
    def run():
        out = tempfile.mktemp(suffix=".json")
        sh(["njsscan", "--json", "-o", out, path], 300)
        d = json.load(open(out)) if os.path.exists(out) else {}
        res = []
        for sect in ("nodejs", "templates"):
            for rule, items in (d.get(sect) or {}).items():
                for it in items:
                    res.append((it.get("file", ""), it.get("line", 0), rule))
        return res
    return run

def a_njsscan_rules(path):
    def run():
        r = sh(["semgrep", "--config", NJS_RULES, "--json", "--quiet", "--metrics", "off", path], 300)
        d = json.loads(r.stdout or "{}")
        return [(x["path"], x["start"]["line"], x["check_id"]) for x in d.get("results", [])]
    return run

def secrets_fixture():
    d = tempfile.mkdtemp(prefix="secrets-")
    open(os.path.join(d, "vuln.env"), "w").write(
        "# planted:aws\nAWS_ACCESS_KEY_ID=redacted: aws key id\n"
        "AWS_SECRET_ACCESS_KEY=wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY\n"
        "# planted:github\nGH_TOKEN=ghp_" + "a1B2c3D4e5F6g7H8i9J0k1L2m3N4o5P6q7R8\n"
        "# planted:stripe\nSTRIPE=sk_live_" + "4eC39HqLyjWDarjtT1zdp7dc\n")
    open(os.path.join(d, "clean.env"), "w").write(
        "AWS_ACCESS_KEY_ID=${AWS_ACCESS_KEY_ID}\nGH_TOKEN=your-token-here\nSTRIPE=\n")
    return d

def a_gitleaks():
    def run():
        d = secrets_fixture()
        rp = tempfile.mktemp(suffix=".json")
        sh([GITLEAKS, "dir", d, "--report-format", "json", "--report-path", rp,
            "--no-banner", "--exit-code", "0"], 180)
        out = json.load(open(rp)) if os.path.exists(rp) else []
        return d, [(os.path.basename(x["File"]), x["StartLine"], x["RuleID"]) for x in out]
    return run

def a_trufflehog():
    def run():
        d = secrets_fixture()
        r = sh([TRUFFLEHOG, "filesystem", d, "--json", "--no-verification", "--no-update"], 240)
        res = []
        for line in r.stdout.splitlines():
            try:
                j = json.loads(line)
            except json.JSONDecodeError:
                continue
            if "SourceMetadata" not in j:
                continue
            src = j["SourceMetadata"].get("Data", {}).get("Filesystem", {})
            res.append((os.path.basename(src.get("file", "")), src.get("line", 0), j.get("DetectorName", "")))
        return d, res
    return run

def a_osv():
    def run():
        r = sh([OSV, "--format", "json", "-r", "fixtures/deps"], 240)
        try:
            d = json.loads(r.stdout)
        except json.JSONDecodeError:
            return []
        res = []
        for src in d.get("results", []):
            p = src.get("source", {}).get("path", "")
            for pkg in src.get("packages", []):
                for v in pkg.get("vulnerabilities", []):
                    res.append((p, 1, v.get("id", "")))
        return res
    return run

def a_codeql(lang, root, suite):
    def run():
        db = tempfile.mkdtemp(prefix=f"codeql-{lang}-")
        cmd = [CODEQL, "database", "create", os.path.join(db, "db"), f"--language={lang}",
               f"--source-root={root}", "--overwrite", "--quiet"]
        if lang == "java":
            # --build-mode=none cannot process these fixtures ("could not process any of it using
            # the 'none' build mode"). A real javac build with the servlet jar on the classpath
            # gives 4/4. Proven 2026-12-10; see VERSIONS.md corrections.
            classes = os.path.join(db, "classes")
            os.makedirs(classes, exist_ok=True)
            srcs = sorted(glob.glob(os.path.join(os.path.abspath(root), "*.java")))
            if not srcs:
                raise RuntimeError(f"no java sources under {root}")
            cp = os.path.join(BIN, "servlet-api.jar")
            cmd.append("--command=javac -proc:none -cp " + cp + " -d " + classes + " " + " ".join(srcs))
        r = sh(cmd, 900)
        if r.returncode != 0:
            raise RuntimeError((r.stderr or r.stdout)[-500:])
        sarif = os.path.join(db, "out.sarif")
        r2 = sh([CODEQL, "database", "analyze", os.path.join(db, "db"), suite,
                 "--format=sarif-latest", f"--output={sarif}", "--quiet"], 1800)
        if not os.path.exists(sarif):
            raise RuntimeError((r2.stderr or r2.stdout)[-500:])
        d = json.load(open(sarif))
        res = []
        for run_ in d.get("runs", []):
            for r3 in run_.get("results", []):
                loc = r3["locations"][0]["physicalLocation"]
                res.append((loc["artifactLocation"]["uri"], loc.get("region", {}).get("startLine", 0),
                            r3.get("ruleId", "")))
        shutil.rmtree(db, ignore_errors=True)
        return res
    return run

def a_joern(lang_dir, query):
    def run():
        out = tempfile.mktemp(suffix=".bin")
        r = sh([JOERN_PARSE, lang_dir, "-o", out], 600)
        if r.returncode != 0:
            raise RuntimeError((r.stderr or r.stdout)[-400:])
        sc = tempfile.mktemp(suffix=".sc")
        # Joern's --param only binds into a script's `@main def exec(...)` entry point. A bare
        # query fails to compile ("Not found: cpgFile") and silently scores 0. Proven 2026-12-10.
        body = query if "@main" in query else "@main def exec(cpgFile: String) = {\n" + query + "\n}\n"
        open(sc, "w").write(body)
        r2 = sh([JOERN, "--script", sc, "--param", f"cpgFile={out}", "--nocolors"], 900)
        shutil.rmtree(out, ignore_errors=True)
        res = []
        for line in r2.stdout.splitlines():
            m = re.match(r"RESULT\t(.+?)\t(\d+)\t(.*)$", line.strip())
            if m:
                res.append((m.group(1), int(m.group(2)), m.group(3)))
        return res
    return run

FAST = {
    "semgrep p/php": (a_semgrep("p/php", "fixtures/php"), "fixtures/php"),
    "semgrep p/java": (a_semgrep("p/java", "fixtures/java"), "fixtures/java"),
    "semgrep p/javascript": (a_semgrep("p/javascript", "fixtures/js"), "fixtures/js"),
    "semgrep p/python": (a_semgrep("p/python", "fixtures/py"), "fixtures/py"),
    "rules/go-sinks": (a_semgrep("rules/go-sinks.yml", "fixtures/go/sinks"), "fixtures/go/sinks"),
    "rules estate-tenant-id": (a_semgrep("rules/estate-tenant-taint.yml", "fixtures/go"), "fixtures/go"),
    "phpcs WordPress": (a_phpcs("fixtures/php"), "fixtures/php"),
    "bandit": (a_bandit("fixtures/py"), "fixtures/py"),
    "njsscan": (a_njsscan("fixtures/js"), "fixtures/js"),
    "njsscan rules via semgrep": (a_njsscan_rules("fixtures/js"), "fixtures/js"),
    "gitleaks": (a_gitleaks(), "SECRETS"),
    "trufflehog": (a_trufflehog(), "SECRETS"),
    "osv-scanner": (a_osv(), "fixtures/deps"),
}

def score(name, findings, root):
    planted = defects(root) if root not in (None, "SECRETS") else None
    if planted is None:
        return None
    flat = [(f, l, t) for f, items in planted.items() for (l, t) in items]
    vuln = [d for d in flat if "clean" not in d[0]]
    caught, fp, other = [], [], 0
    used = set()
    for f, line, rule in findings:
        base = os.path.basename(f)
        best, bestd = None, 99
        for d in vuln:
            if d[0] != base:
                continue
            dist = abs(d[1] - int(line or 0))
            if dist < bestd and dist <= 3:
                best, bestd = d, dist
        if best and (best[0], best[1]) not in used:
            used.add((best[0], best[1]))
            caught.append((best[2], rule, best[1]))
        elif "clean" in base:
            fp.append((base, line, rule))
        else:
            other += 1
    missed = [d[2] for d in vuln if (d[0], d[1]) not in used]
    return {"tool": name, "total": len(vuln), "caught": caught, "missed": missed,
            "fp": fp, "unmatched": other}

def main():
    slow = "--slow" in sys.argv
    rows = []
    for name, (run, root) in FAST.items():
        try:
            out = run()
            if root == "SECRETS":
                d, findings = out
                rows.append(score(name, findings, d) or {"tool": name, "error": "no seed"})
                shutil.rmtree(d, ignore_errors=True)
                continue
            if name == "osv-scanner":
                rows.append({"tool": name, "total": 2, "caught": [c for c in out if "vuln" in c[0]],
                             "missed": [] if any("vuln" in c[0] for c in out) else ["lodash 4.17.15"],
                             "fp": [c for c in out if "clean" in c[0]], "unmatched": 0})
                continue
            rows.append(score(name, out, root) or {"tool": name, "error": "no seed"})
        except Exception as e:  # noqa: BLE001
            rows.append({"tool": name, "error": f"{type(e).__name__}: {e}"})
    if slow:
        try:
            rows.append(score("codeql javascript", a_codeql("javascript", "fixtures/js",
                         "codeql/javascript-queries:codeql-suites/javascript-security-extended.qls")(), "fixtures/js"))
        except Exception as e:  # noqa: BLE001
            rows.append({"tool": "codeql javascript", "error": f"{type(e).__name__}: {e}"})
        try:
            rows.append(score("codeql java", a_codeql("java", "fixtures/java",
                         "codeql/java-queries:codeql-suites/java-security-extended.qls")(), "fixtures/java"))
        except Exception as e:  # noqa: BLE001
            rows.append({"tool": "codeql java", "error": f"{type(e).__name__}: {e}"})
        q = ('importCpg(cpgFile)\n'
             'cpg.call.name("eval|exec|query").map(c => s"RESULT\\t${c.method.filename}\\t${c.lineNumber.getOrElse(0)}\\t${c.methodFullName}").l.foreach(println)\n')
        try:
            rows.append(score("joern js", a_joern("fixtures/js", q)(), "fixtures/js"))
        except Exception as e:  # noqa: BLE001
            rows.append({"tool": "joern js", "error": f"{type(e).__name__}: {e}"})
    for s in rows:
        if "error" in s:
            print(f"{s['tool']}: ERROR {s['error']}")
        else:
            print(f"{s['tool']}: {len(s['caught'])}/{s['total']} caught, missed={s['missed']}, fp={len(s['fp'])}, unmatched={s['unmatched']}")
    if "--json" in sys.argv:
        open("PROOF.json", "w").write(json.dumps(rows, indent=1, default=str))

if __name__ == "__main__":
    main()
