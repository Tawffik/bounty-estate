"""Turn the raw mitmproxy JSONL log into a clean summary of the requests that matter.

    python3 -m vh.proxy_summary --log out/demo/proxy.jsonl [--json] [--body 3]

The raw log is the evidence and is never rewritten. The summary is what a
report cites: one row per request, static assets folded away, with the
timestamps, status codes and bodies still reachable from the raw log.
"""
import argparse
import base64
import json
from urllib.parse import urlparse

STATIC_EXT = (".css", ".js", ".mjs", ".map", ".svg", ".png", ".jpg", ".jpeg",
              ".gif", ".webp", ".ico", ".woff", ".woff2", ".ttf")


def load(path):
    """Read the JSONL log. Returns (meta, flows, errors)."""
    meta, flows, errors = {}, [], []
    with open(path, "r", encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            try:
                rec = json.loads(line)
            except json.JSONDecodeError:
                continue
            kind = rec.get("kind")
            if kind == "meta":
                meta = rec
            elif kind == "error":
                errors.append(rec)
            elif kind == "flow":
                flows.append(rec)
    return meta, flows, errors


def _is_static(rec):
    path = urlparse(rec["url"]).path.lower()
    return path.endswith(STATIC_EXT)


def summarize(flows, errors=None, include_static=False, host=None):
    """Build the summary object. `host` limits to one host (e.g. 127.0.0.1)."""
    errors = errors or []
    rows = []
    t0 = min((f["t_start"] for f in flows), default=0.0)
    for i, f in enumerate(flows):
        if host and f.get("host") != host:
            continue
        static = _is_static(f)
        if static and not include_static:
            continue
        ctype = (f.get("content_type") or "").split(";")[0].strip()
        api_like = ("json" in ctype) or f["path"].startswith("/api") or f["method"] != "GET"
        rows.append({
            "i": len(rows) + 1,
            "t": round(f["t_start"] - t0, 3),
            "t_wall": f["t_start"],
            "method": f["method"],
            "status": f["status"],
            "path": f["path"],
            "url": f["url"],
            "ms": f["duration_ms"],
            "bytes": f.get("resp_body_len", 0),
            "ctype": ctype,
            "static": static,
            "matters": api_like or f["status"] >= 400,
            "req_body_len": f.get("req_body_len", 0),
            "flow_id": f["id"],
        })
    by_status = {}
    for r in rows:
        by_status[str(r["status"])] = by_status.get(str(r["status"]), 0) + 1
    return {
        "captured": len(flows),
        "errors": len(errors),
        "shown": len(rows),
        "hidden_static": sum(1 for f in flows if _is_static(f)) if not include_static else 0,
        "t0_wall": t0,
        "duration_s": round((max((f["t_end"] for f in flows), default=t0) - t0), 3),
        "by_status": by_status,
        "bytes_total": sum(f.get("resp_body_len", 0) for f in flows),
        "requests": rows,
        "error_rows": errors,
    }


def print_table(summary):
    print(f"captured {summary['captured']} requests"
          f" ({summary['hidden_static']} static hidden), "
          f"{summary['errors']} errors, {summary['bytes_total']} bytes, "
          f"{summary['duration_s']}s")
    print(f"{'#':>3}  {'t(s)':>6}  {'method':<6} {'status':>6}  {'ms':>7}  {'bytes':>7}  path")
    for r in summary["requests"]:
        print(f"{r['i']:>3}  {r['t']:>6.2f}  {r['method']:<6} {r['status']:>6}  "
              f"{r['ms']:>7.1f}  {r['bytes']:>7}  {r['path']}")


def body_of(flows, index):
    """Decode the response body of the index-th flow (1-based, as printed)."""
    f = flows[index - 1]
    raw = f.get("resp_body_b64")
    if not raw:
        return ""
    data = base64.b64decode(raw)
    try:
        return data.decode("utf-8")
    except UnicodeDecodeError:
        return f"<{len(data)} bytes of binary>"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--log", required=True)
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--include-static", action="store_true")
    ap.add_argument("--host", default=None)
    ap.add_argument("--body", type=int, default=0, help="print response body of request #N")
    a = ap.parse_args()
    meta, flows, errors = load(a.log)
    s = summarize(flows, errors, a.include_static, a.host)
    if a.body:
        print(body_of(flows, a.body))
        return
    if a.json:
        print(json.dumps(s, indent=1))
    else:
        print_table(s)


if __name__ == "__main__":
    main()
