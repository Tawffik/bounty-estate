"""mitmproxy addon: record every request/response as JSONL evidence.

Loaded by mitmdump:
    VH_PROXY_LOG=/path/proxy.jsonl mitmdump -q -p 8080 -s vh/proxy_addon.py \
        --set allow_hosts='127\\.0\\.0\\.1'

One JSON object per line, written as soon as the response body is complete.
Bodies are base64 so the log is byte-exact and still line-delimited JSON.
"""
import base64
import json
import os
import time

from mitmproxy import http

MAX_BODY = int(os.environ.get("VH_PROXY_MAX_BODY", "400000"))
OUT_PATH = os.environ.get("VH_PROXY_LOG", "proxy.jsonl")


def _b64(data: bytes, limit: int):
    if data is None:
        return None, 0, False
    n = len(data)
    truncated = n > limit
    chunk = data[:limit]
    return base64.b64encode(chunk).decode("ascii"), n, truncated


def _headers(msg):
    try:
        return [[k, v] for k, v in msg.headers.items(multi=True)]
    except Exception:
        return []


class Capture:
    def __init__(self):
        self.fh = open(OUT_PATH, "w", encoding="utf-8", buffering=1)
        self.meta = {
            "kind": "meta",
            "started_at": time.time(),
            "pid": os.getpid(),
            "max_body": MAX_BODY,
            "log": os.path.abspath(OUT_PATH),
        }
        self.fh.write(json.dumps(self.meta) + "\n")

    def _write(self, rec):
        self.fh.write(json.dumps(rec) + "\n")

    def responseheaders(self, flow: http.HTTPFlow):
        # buffer the body so the response hook sees all of it
        if flow.response is not None:
            flow.response.stream = False

    def response(self, flow: http.HTTPFlow):
        req, resp = flow.request, flow.response
        req_b64, req_len, req_tr = _b64(req.get_content(strict=False), MAX_BODY)
        resp_b64, resp_len, resp_tr = _b64(resp.get_content(strict=False), MAX_BODY)
        t_start = req.timestamp_start or time.time()
        t_end = resp.timestamp_end or time.time()
        self._write({
            "kind": "flow",
            "id": flow.id,
            "t_start": round(t_start, 4),
            "t_end": round(t_end, 4),
            "duration_ms": round((t_end - t_start) * 1000, 1),
            "method": req.method,
            "scheme": req.scheme,
            "host": req.host,
            "port": req.port,
            "path": req.path,
            "url": req.pretty_url,
            "http_version": req.http_version,
            "req_headers": _headers(req),
            "req_body_b64": req_b64,
            "req_body_len": req_len,
            "req_body_truncated": req_tr,
            "status": resp.status_code,
            "status_text": resp.reason,
            "resp_headers": _headers(resp),
            "resp_body_b64": resp_b64,
            "resp_body_len": resp_len,
            "resp_body_truncated": resp_tr,
            "content_type": resp.headers.get("content-type", ""),
            "client": list(flow.client_conn.peername) if flow.client_conn.peername else None,
            "server": list(flow.server_conn.peername) if flow.server_conn.peername else None,
        })

    def error(self, flow: http.HTTPFlow):
        self._write({
            "kind": "error",
            "id": flow.id,
            "t_start": round(flow.request.timestamp_start or time.time(), 4),
            "method": flow.request.method,
            "url": flow.request.pretty_url,
            "error": str(flow.error),
        })

    def done(self):
        try:
            self.fh.close()
        except Exception:
            pass


addons = [Capture()]
