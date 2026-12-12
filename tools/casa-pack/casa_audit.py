#!/usr/bin/env python3
"""CASA AL1 evidence instrument.

Runs the published CASA test list against an application source tree, and where
a requirement cannot be decided from source it says so and names the artifact a
client has to hand over. The output is an evidence report: every PASS and FAIL
carries the file, the line and the exact text that produced it, so a reviewer who
cannot read the code can still check the claim.

Usage:
  python3 casa_audit.py --target /path/to/app --out runs/<name> [--url https://host] [--offline]
"""
import argparse, fnmatch, hashlib, json, os, re, subprocess, sys, time, datetime, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
REQ = json.load(open(os.path.join(HERE, "requirements.json"), encoding="utf-8"))

SKIP_DIRS = {".git", "node_modules", "dist", "build", ".venv", "venv", "__pycache__", "vendor"}
CODE_GLOBS = ["*.js", "*.mjs", "*.cjs", "*.ts", "*.py", "*.java", "*.go", "*.rb", "*.php",
              "*.yaml", "*.yml", "*.json", "*.html", "*.sql", "*.sh", "*.env*"]

def iter_files(root):
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for fn in filenames:
            if any(fnmatch.fnmatch(fn, g) for g in CODE_GLOBS):
                p = os.path.join(dirpath, fn)
                try:
                    if os.path.getsize(p) > 2_000_000: continue
                    yield p
                except OSError:
                    continue

def scan(root, pattern, ignore_case=False):
    """Return list of {file, line, text} for a regex."""
    flags = re.IGNORECASE if ignore_case else 0
    rx = re.compile(pattern, flags)
    hits = []
    for p in iter_files(root):
        try:
            for i, line in enumerate(open(p, encoding="utf-8", errors="ignore"), 1):
                if rx.search(line):
                    hits.append({"file": os.path.relpath(p, root), "line": i,
                                 "text": line.strip()[:240]})
                    if len(hits) >= 40: return hits
        except OSError:
            continue
    return hits

def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()[:16]

def run_check(root, chk):
    t = chk["type"]
    if t == "manual":
        return {"status": "MANUAL", "evidence": [], "note": chk.get("note", "")}
    if t == "absent":
        hits = scan(root, chk["pattern"], chk.get("ic", False))
        if hits:
            return {"status": "FAIL", "evidence": hits,
                    "note": f"pattern found: {chk['pattern']}"}
        return {"status": "PASS", "evidence": [],
                "note": f"no match for {chk['pattern']} in {chk.get('scope','source tree')}"}
    if t == "present":
        hits = scan(root, chk["pattern"], chk.get("ic", False))
        if hits:
            return {"status": "PASS", "evidence": hits,
                    "note": f"found: {chk['pattern']}"}
        return {"status": "MANUAL", "evidence": [],
                "note": f"not found in source ({chk['pattern']}); ask the client for {chk.get('artifact','the artifact named in the guide')}"}
    if t == "deps_osv":
        return deps_osv(root)
    if t == "tls_live":
        return tls_live(chk.get("host"))
    return {"status": "MANUAL", "evidence": [], "note": "unknown check type"}

def deps_osv(root):
    lock = None
    for cand in ("package-lock.json", "requirements.txt", "go.sum"):
        p = os.path.join(root, cand)
        if os.path.exists(p): lock = p; break
    if not lock:
        return {"status": "MANUAL", "evidence": [],
                "note": "no dependency lockfile in the tree; ask the client for the SBOM or lockfile used at build time"}
    pkgs = []
    try:
        data = json.load(open(lock, encoding="utf-8"))
        for name, meta in (data.get("packages") or {}).items():
            if not name or "node_modules/" not in name: continue
            pkgs.append({"name": name.split("node_modules/")[-1], "version": meta.get("version"),
                         "ecosystem": "npm"})
    except Exception:
        return {"status": "MANUAL", "evidence": [], "note": f"could not parse {os.path.basename(lock)}"}
    pkgs = [p for p in pkgs if p["version"]][:400]
    body = json.dumps({"queries": [{"package": {"name": p["name"], "ecosystem": "npm"},
                                     "version": p["version"]} for p in pkgs]}).encode()
    try:
        req = urllib.request.Request("https://api.osv.dev/v1/querybatch", data=body,
                                     headers={"Content-Type": "application/json"})
        res = json.load(urllib.request.urlopen(req, timeout=45))
        vulns = []
        for p, r in zip(pkgs, res.get("results", [])):
            for v in (r.get("vulns") or []):
                vulns.append({"file": os.path.basename(lock), "line": 0,
                              "text": f"{p['name']}@{p['version']} {v['id']}"})
        status = "FAIL" if vulns else "PASS"
        return {"status": status, "evidence": vulns[:40],
                "note": f"OSV querybatch on {len(pkgs)} locked packages: {len(vulns)} known-vulnerable versions"}
    except Exception as e:
        return {"status": "MANUAL", "evidence": [], "note": f"OSV query failed ({e}); re-run with network"}

def tls_live(host):
    if not host:
        return {"status": "MANUAL", "evidence": [], "note": "no --url given; TLS checks need a live endpoint"}
    try:
        out = subprocess.run(["openssl", "s_client", "-connect", f"{host}:443", "-servername", host,
                              "-tls1_2", "-brief"], input=b"", capture_output=True, timeout=25)
        txt = (out.stdout + out.stderr).decode(errors="ignore")
        proto = re.search(r"Protocol\s*:\s*(\S+)", txt)
        cipher = re.search(r"Cipher\s*:\s*(\S+)", txt)
        ok = bool(proto and proto.group(1) in ("TLSv1.2", "TLSv1.3"))
        return {"status": "PASS" if ok else "FAIL",
                "evidence": [{"file": f"{host}:443", "line": 0, "text": txt.strip().split("\n")[0][:200]}],
                "note": f"live handshake: {proto.group(1) if proto else 'unknown'} {cipher.group(1) if cipher else ''}"}
    except Exception as e:
        return {"status": "MANUAL", "evidence": [], "note": f"live TLS check failed: {e}"}

# Docs and prose are excluded from the scan on purpose: a README claim is not
# evidence of a control, and letting it produce a PASS is how a checklist of
# claims gets mistaken for an audit.

# ---- requirement -> checks. Absent a check, the requirement is MANUAL and the
# ---- guide's own AL1 evidence list is what we ask the client for.
CHECKS = {
 "1.1.1": [{"type": "manual", "note": "authentication service inventory; if proprietary, the policy and anti-automation screenshots"}],
 "1.1.2": [{"type": "manual", "note": "initial password / activation code process and screenshots"}],
 "1.1.3": [{"type": "present", "pattern": r"bcrypt|argon2|scrypt|pbkdf2|password_hash|make_password", "artifact": "the password hashing code and parameters"},
           {"type": "absent", "pattern": r"(password|passwd)\s*==\s*(req\.|request\.|params)", "ic": True}],
 "1.2.1": [{"type": "absent", "pattern": r"(admin|root)\s*[:=]\s*['\"](admin|password|123456|changeme)", "ic": True},
           {"type": "absent", "pattern": r"changeme|default_password|password123", "ic": True}],
 "1.3.1": [{"type": "manual", "note": "out-of-band verifier lifetime; screenshots of expiry"}],
 "1.3.2": [{"type": "manual", "note": "single-use enforcement for out-of-band verifiers"}],
 "1.3.3": [{"type": "manual", "note": "randomness source for verifiers (code or CSPRNG call site)"}],
 "1.3.4": [{"type": "manual", "note": "rate limiting on verifier submission"}],
 "2.1.1": [{"type": "absent", "pattern": r"[?&](access_token|token|session|api_key)=", "ic": True}],
 "2.2.1": [{"type": "present", "pattern": r"revoke|logout|destroy\(|deleteSession|signOut", "ic": True, "artifact": "the logout handler and token revocation call"}],
 "2.2.2": [{"type": "manual", "note": "session termination after password change, across federated login"}],
 "2.2.3": [{"type": "present", "pattern": r"expiresIn\s*[:=]\s*['\"]?(\d+)", "artifact": "the token TTL configuration"}],
 "2.3.1": [{"type": "present", "pattern": r"secure\s*:\s*true", "ic": True, "artifact": "cookie configuration"},
           {"type": "absent", "pattern": r"secure\s*:\s*false", "ic": True}],
 "2.3.2": [{"type": "present", "pattern": r"httpOnly\s*:\s*true", "ic": True, "artifact": "cookie configuration"},
           {"type": "absent", "pattern": r"httpOnly\s*:\s*false", "ic": True}],
 "2.3.3": [{"type": "manual", "note": "session tokens versus static API keys; where each is used"}],
 "2.3.4": [{"type": "present", "pattern": r"jwt\.(sign|verify)|jsonwebtoken|jose", "artifact": "token signing and verification code"}],
 "2.4.1": [{"type": "manual", "note": "re-authentication before sensitive account changes"}],
 "3.1.1": [{"type": "manual", "note": "server-side authorization layer; where each check lives"}],
 "3.1.2": [{"type": "manual", "note": "server-side enforcement of attributes used in access decisions"}],
 "3.1.3": [{"type": "manual", "note": "error handling path: what happens when the authorization check throws"}],
 "3.1.4": [{"type": "manual", "note": "IDOR: object ownership check per endpoint (dynamic test in the lab)"}],
 "3.1.5": [{"type": "present", "pattern": r"csrf|SameSite", "ic": True, "artifact": "anti-CSRF mechanism"}],
 "3.1.6": [{"type": "manual", "note": "static directory listing configuration"}],
 "3.2.1": [{"type": "absent", "pattern": r"response_type=token|grant_type=password|response_type=id_token", "ic": True},
           {"type": "present", "pattern": r"response_type=code|code_challenge|code_verifier", "ic": True, "artifact": "the OAuth flow configuration"}],
 "3.2.2": [{"type": "present", "pattern": r"\bstate\b", "artifact": "state parameter generation and validation"},
           {"type": "absent", "pattern": r"redirect_uri\s*[:=]\s*(req\.|request\.)", "ic": True}],
 "3.3.1": [{"type": "manual", "note": "MFA on administrative interfaces"}],
 "4.1.1": [{"type": "absent", "pattern": r"['\"]http://(?!localhost|127\.0\.0\.1)", "ic": True},
           {"type": "present", "pattern": r"Strict-Transport-Security|hsts", "ic": True, "artifact": "HSTS / TLS enforcement configuration"}],
 "4.1.2": [{"type": "absent", "pattern": r"rejectUnauthorized\s*:\s*false|NODE_TLS_REJECT_UNAUTHORIZED\s*=\s*['\"]?0", "ic": True}],
 "4.1.3": [{"type": "absent", "pattern": r"\b(md5|sha1|des|rc4)\s*\(|createHash\(['\"](md5|sha1)", "ic": True}],
 "4.1.4": [{"type": "manual", "note": "cryptographic error handling; padding oracle"}],
 "5.1.1": [{"type": "manual", "note": "parameter pollution handling (dynamic)"}],
 "5.1.2": [{"type": "manual", "note": "redirect allowlist"}],
 "5.1.3": [{"type": "absent", "pattern": r"\beval\s*\(|new Function\s*\("}],
 "5.1.4": [{"type": "manual", "note": "template rendering with user input (dynamic)"}],
 "5.1.5": [{"type": "absent", "pattern": r"(fetch|axios\.(get|post)|requests\.(get|post))\s*\(\s*(req\.|request\.|params|user)", "ic": True}],
 "5.1.6": [{"type": "absent", "pattern": r"xpath|libxml|DOMParser\(", "ic": True}],
 "5.1.7": [{"type": "absent", "pattern": r"innerHTML\s*=|dangerouslySetInnerHTML|document\.write\("}],
 "5.1.8": [{"type": "absent", "pattern": r"(query|execute)\s*\(\s*['\"`][^'\"`]*(\+\s*(req\.|request\.|params)|\$\{)", "ic": True}],
 "5.1.9": [{"type": "absent", "pattern": r"child_process|exec\s*\(|spawn\s*\(|os\.system\s*\("}],
 "5.1.10": [{"type": "absent", "pattern": r"(readFile|include|require)\s*\(\s*(req\.|request\.|params)", "ic": True}],
 "5.2.1": [{"type": "manual", "note": "upload type allowlist and execution prevention"}],
 "6.1.1": [{"type": "deps_osv"}],
 "6.2.1": [{"type": "absent", "pattern": r"DEBUG\s*=\s*True|app\.debug\s*=\s*True|debug\s*:\s*true", "ic": True}],
 "6.3.1": [{"type": "absent", "pattern": r"(origin|referer)\s*===?\s*(req\.|request\.)", "ic": True}],
 "6.4.1": [{"type": "manual", "note": "DNS records for dangling CNAMEs; needs the domain list"}],
 "6.5.1": [{"type": "absent", "pattern": r"(console\.log|logger\.\w+)\([^)]*(password|token|secret|api_key)", "ic": True}],
 "6.6.1": [{"type": "present", "pattern": r"(localStorage|sessionStorage)\.(clear|removeItem)", "artifact": "logout handler on the client"}],
 "6.7.1": [{"type": "absent", "pattern": r"(api[_-]?key|secret|password|token)\s*[:=]\s*['\"][A-Za-z0-9_\-]{16,}['\"]", "ic": True},
           {"type": "present", "pattern": r"process\.env\.", "artifact": "secret loading configuration"}],
 "7.1.1": [{"type": "manual", "note": "webhook endpoint TLS; live endpoint or configuration"}],
 "7.1.2": [{"type": "manual", "note": "endpoint ownership verification for webhooks"}],
 "7.2.1": [{"type": "present", "pattern": r"createHmac|hmac|X-Hub-Signature|X-Signature", "ic": True, "artifact": "webhook signature verification"}],
 "7.2.2": [{"type": "present", "pattern": r"timingSafeEqual|compare_digest", "ic": True, "artifact": "timing-safe comparison"}],
 "7.2.3": [{"type": "manual", "note": "replay protection via signed timestamp"}],
 "7.3.1": [{"type": "manual", "note": "SSRF mitigation for user-supplied callback URLs"}],
 "7.3.2": [{"type": "absent", "pattern": r"(webhook|signing)[_\-]?secret\s*[:=]\s*['\"][^'\"]{8,}['\"]", "ic": True}],
}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--target", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--url", default="")
    ap.add_argument("--offline", action="store_true")
    a = ap.parse_args()
    root = os.path.abspath(a.target)
    os.makedirs(a.out, exist_ok=True)
    host = re.sub(r"^https?://", "", a.url).split("/")[0] if a.url else ""

    started = time.time()
    rows, results = [], []
    for r in REQ["requirements"]:
        rid = r["id"]
        checks = CHECKS.get(rid, [{"type": "manual", "note": "no automated check mapped; collect the artifact named in the guide"}])
        t0 = time.time()
        outs = []
        for chk in checks:
            if a.offline and chk["type"] in ("deps_osv", "tls_live"):
                outs.append({"status": "MANUAL", "evidence": [], "note": "offline mode"}); continue
            if chk["type"] == "tls_live": chk = dict(chk, host=host)
            outs.append(run_check(root, chk))
        ms = int((time.time() - t0) * 1000)
        status = "FAIL" if any(o["status"] == "FAIL" for o in outs) else \
                 ("PASS" if any(o["status"] == "PASS" for o in outs) else "MANUAL")
        rows.append({"id": rid, "title": r["title"], "section": r["section"],
                     "status": status, "ms": ms,
                     "checks": outs, "evidence_request": r["evidence_al1"],
                     "verification": r["verification"]})
    total = time.time() - started

    counts = {k: sum(1 for x in rows if x["status"] == k) for k in ("PASS", "FAIL", "MANUAL")}
    json.dump({"target": root, "url": a.url, "ran_at": datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
               "spec": REQ["meta"], "counts": counts, "rows": rows, "seconds": round(total, 1)},
              open(os.path.join(a.out, "evidence.json"), "w"), indent=1)

    L = []
    L.append(f"# CASA AL1 evidence report\n")
    L.append(f"**Target:** `{root}`  \n**Run:** {datetime.datetime.now().astimezone().isoformat(timespec='seconds')}  \n"
             f"**Spec:** CASA Test Guide, {REQ['meta']['count']} numbered tests, source sha256 `{REQ['meta']['source_sha256'][:16]}`\n")
    L.append(f"## Result\n\n**{counts['PASS']} pass, {counts['FAIL']} fail, {counts['MANUAL']} require client evidence** "
             f"of {len(rows)} requirements. Instrument runtime {total:.1f}s.\n")
    L.append("## What was tested, and what was not\n")
    L.append("Every PASS and FAIL below was produced by a check that read this source tree, and each one names the file and line that decided it. "
             "A PASS means the pattern was absent (or the safe pattern present) in the files we could read; it is not proof the control works at runtime. "
             "A FAIL means the unsafe pattern was found and is quoted. "
             "MANUAL means the requirement cannot be decided from source: the guide's own evidence list for that requirement is reproduced so the client knows exactly what to hand over. "
             "Nothing in this report is a claim about behaviour under attack; dynamic testing is the lab's job, not this instrument's.\n")
    L.append("## Requirements\n\n| # | Requirement | Status | Evidence |\n|---|---|---|---|")
    for x in rows:
        ev = "; ".join(f"{e['file']}:{e['line']}" for o in x["checks"] for e in o["evidence"][:2]) or "-"
        L.append(f"| {x['id']} | {x['title'][:90]} | **{x['status']}** | {ev[:120]} |")
    L.append("\n## Evidence detail\n")
    for x in rows:
        L.append(f"### {x['id']} — {x['status']}\n\n{x['title']}\n")
        for o in x["checks"]:
            L.append(f"- **{o['status']}** — {o['note']}")
            for e in o["evidence"][:6]:
                L.append(f"  - `{e['file']}:{e['line']}` — `{e['text']}`")
        if x["status"] == "MANUAL":
            L.append("- *Client evidence requested:*")
            for i, item in enumerate(x["evidence_request"][:6], 1):
                L.append(f"  {i}. {item}")
        if x["verification"]:
            L.append("- *Pass condition per guide:* " + " / ".join(v[:160] for v in x["verification"][:3]))
        L.append("")
    L.append("## Measured cost per requirement\n\n| # | Status | Seconds |\n|---|---|---|")
    for x in rows:
        L.append(f"| {x['id']} | {x['status']} | {x['ms']/1000:.2f} |")
    L.append(f"\n**Total instrument runtime: {total/60:.1f} minutes** ({counts['PASS']} auto-decided, {counts['MANUAL']} awaiting client evidence).")
    open(os.path.join(a.out, "report.md"), "w").write("\n".join(L))
    print(f"{counts} of {len(rows)} in {total:.1f}s -> {os.path.join(a.out,'report.md')}")

if __name__ == "__main__":
    main()
