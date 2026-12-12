#!/usr/bin/env python3
"""Superdrug page-context request harness.

Every request runs as an XHR from a tab on https://www.superdrug.com with
credentials:"include" and the canonical header set from
programmes/superdrug/00-brief/akamai-403-method.md. Never navigates to an API path.

Usage:
  python3 sd_harness.py --sheet sheet.json --out rows.jsonl [--lease L] [--pace 2.0]
                        [--dwell 0] [--max N] [--no-identity]

Sheet: {"requests":[{"id":"R1","method":"GET","path":"/api/v2/sd/...","auth":true,"body":null}]}
Row:   one JSON object per line, with the classification and the uid the token resolved to.
"""
import argparse, json, os, subprocess, sys, time, tempfile, re

JS = r'''
const cfg = __CFG__;
const ls = k => { try { return localStorage.getItem(k) || ""; } catch(e) { return ""; } };
let token = "";
try { token = ((JSON.parse(ls("spartacus\u26bf\u26bfauth")||"{}").token)||{}).access_token || ""; } catch(e) {}
const headers = {"Accept":"application/json, text/plain, */*", "X-Anonymous-Consents":"%5B%5D"};
const pid = ls("personalization-id"); const pt = ls("personalization-time");
if (pid) headers["occ-personalization-id"] = pid;
if (pt) headers["occ-personalization-time"] = pt;
if (cfg.body !== null && cfg.body !== undefined) headers["Content-Type"] = "application/json";
if (cfg.auth && token) headers["Authorization"] = "Bearer " + token;
const t0 = Date.now();
let out = {id: cfg.id, method: cfg.method, path: cfg.path, auth: !!cfg.auth, token_present: !!token};
try {
  const r = await fetch("https://api.superdrug.com" + cfg.path, {
    method: cfg.method, credentials: "include", headers: headers,
    body: (cfg.body !== null && cfg.body !== undefined) ? JSON.stringify(cfg.body) : undefined
  });
  const t = await r.text();
  out.status = r.status;
  out.ctype = r.headers.get("content-type") || "";
  out.len = t.length;
  out.body = t.slice(0, 800);
  out.ms = Date.now() - t0;
} catch (e) { out.error = String(e); out.ms = Date.now() - t0; }
return out;
'''

def classify(row):
    if row.get("error"):
        return "transport-error"
    st = row.get("status"); ct = (row.get("ctype") or "").lower(); body = row.get("body") or ""
    low = body.lower()
    if st == 428 or "sec-cp-challenge" in low:
        return "adaptive-challenge"
    if "edgesuite.net" in low or ("<html" in low and "access denied" in low):
        return "edge-akamai"
    if st == 403 and ct.startswith("application/json"):
        return "app-denial-json"
    if st == 403 and row.get("len") == 0:
        return "app-denial-empty"
    if st in (401, 403):
        return "app-denial"
    if 200 <= st < 300:
        return "ok"
    return "other"

def run_js(script, lease, timeout=90):
    with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False) as f:
        f.write(script); path = f.name
    cmd = ["tools", "cloud_browser", "execute-js", "--lease-id", lease,
           "--tab-id", "1", "--script-file", path, "--json"]
    p = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
    os.unlink(path)
    if p.returncode != 0:
        return {"error": "tool-exit-%d: %s" % (p.returncode, (p.stderr or p.stdout)[:300])}
    try:
        payload = json.loads(p.stdout)
    except Exception:
        return {"error": "unparseable: " + p.stdout[:300]}
    content = payload.get("content")
    if isinstance(content, str):
        try: return json.loads(content)
        except Exception: return {"error": "unparseable content: " + content[:200]}
    if isinstance(content, dict): return content
    return {"error": "no content"}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sheet", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--lease", required=True)
    ap.add_argument("--pace", type=float, default=2.0)
    ap.add_argument("--dwell", type=float, default=0.0)
    ap.add_argument("--max", type=int, default=0)
    ap.add_argument("--no-identity", action="store_true")
    a = ap.parse_args()

    if a.dwell: time.sleep(a.dwell)
    rows = []
    if not a.no_identity:
        ident = run_js(JS.replace("__CFG__", json.dumps({"id":"IDENTITY","method":"GET",
            "path":"/api/v2/sd/users/current?fields=BASIC","auth":True,"body":None})), a.lease)
        ident["classification"] = classify(ident)
        uid = ""
        if ident.get("status") == 200:
            m = re.search(r'"uid"\s*:\s*"([^"]+)"', ident.get("body") or "")
            if m: uid = m.group(1)
        ident["uid"] = uid
        rows.append(ident)
        print("IDENTITY", ident.get("status"), ident.get("classification"), "uid=" + (uid or "-"), file=sys.stderr)
        if ident.get("status") != 200:
            print("identity control failed; stopping before any row is recorded", file=sys.stderr)
            with open(a.out, "a") as f: f.write(json.dumps(ident) + "\n")
            return 2
        with open(a.out, "a") as f: f.write(json.dumps(ident) + "\n")
        time.sleep(a.pace)

    sheet = json.load(open(a.sheet))
    reqs = sheet.get("requests", [])
    if a.max: reqs = reqs[:a.max]
    for i, req in enumerate(reqs):
        row = run_js(JS.replace("__CFG__", json.dumps(req)), a.lease)
        row["classification"] = classify(row)
        row["uid"] = rows[0].get("uid") if rows else ""
        rows.append(row)
        with open(a.out, "a") as f: f.write(json.dumps(row) + "\n")
        print("%-14s %-6s %-3s %-18s %s" % (row.get("id"), row.get("method"),
              row.get("status"), row.get("classification"), row.get("path")), file=sys.stderr)
        if row.get("classification") == "edge-akamai":
            print("edge refusal: stopping. Wait 3-5 minutes of quiet before the next row.", file=sys.stderr)
            break
        time.sleep(a.pace)
    return 0

if __name__ == "__main__":
    sys.exit(main())
