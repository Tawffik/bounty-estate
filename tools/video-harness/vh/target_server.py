"""A harmless local target site used to prove the harness.

Serves a small page plus three JSON endpoints. Nothing here touches the
network: it is bound to 127.0.0.1 on a free port, for the length of one run.

    python3 -m vh.target_server --port 8099      # or start_server(port) in-process
"""
import argparse
import json
import os
import ssl
import threading
import time
import uuid
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

STARTED = time.time()

# one demo account, one session table; nothing here leaves 127.0.0.1
DEMO_USER = "demo"
DEMO_PASS = "demo-pass"

# Sessions outlive the process, the way a real target's do. Without this a saved
# storage state would look expired on the next run for a reason that belongs to
# the demo server, not to the harness.
SESS_FILE = Path(os.environ.get("VH_SESSIONS", "/tmp/vh-demo-sessions.json"))


def _load_sessions():
    try:
        return json.loads(SESS_FILE.read_text())
    except Exception:
        return {}


def _save_sessions():
    try:
        SESS_FILE.write_text(json.dumps(SESSIONS))
    except Exception:
        pass


SESSIONS = _load_sessions()   # sid -> user


def _cookie(handler, name):
    raw = handler.headers.get("Cookie") or ""
    for part in raw.split(";"):
        k, _, v = part.strip().partition("=")
        if k == name:
            return v
    return None


def _current_user(handler):
    sid = _cookie(handler, "sid")
    return SESSIONS.get(sid) if sid else None

PAGE = """<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><title>Harness Demo Target</title>
<link rel="stylesheet" href="/static/style.css">
</head><body>
<header class="bar">
  <img src="/static/logo.svg" alt="" width="28" height="28">
  <div>
    <h1>Harness Demo Target</h1>
    <p class="sub">local test target &middot; no real data</p>
  </div>
</header>
<main>
  <section class="card">
    <label for="query">Search the demo index</label>
    <div class="row">
      <input id="query" placeholder="try: invoice" value="">
      <button id="btn-search" class="primary">Search</button>
      <button id="btn-status">Check status</button>
    </div>
    <p class="hint">Status: <span id="status" class="chip">idle</span></p>
    <ul id="results" class="results"><li class="empty">no search yet</li></ul>
  </section>
  <section class="card">
    <label for="note">Save a note</label>
    <div class="row">
      <textarea id="note" rows="2">recorded by the harness</textarea>
      <button id="btn-save" class="primary">Save note</button>
    </div>
    <p class="hint">Last save: <span id="note-status" class="chip">none</span></p>
  </section>
</main>
<footer>served by vh.target_server &middot; every request is proxied and captured</footer>
<script>
const $ = (s) => document.querySelector(s);
async function j(url, opts) {
  const r = await fetch(url, Object.assign({cache: "no-store"}, opts || {}));
  return {status: r.status, body: await r.json()};
}
$("#btn-status").onclick = async () => {
  const {status, body} = await j("/api/status");
  $("#status").textContent = status + " " + body.status + " / " + body.build;
};
$("#btn-search").onclick = async () => {
  const q = $("#query").value || "invoice";
  const {status, body} = await j("/api/search?q=" + encodeURIComponent(q));
  const ul = $("#results");
  ul.innerHTML = "";
  if (!body.items.length) { ul.innerHTML = '<li class="empty">no matches</li>'; return; }
  for (const it of body.items) {
    const li = document.createElement("li");
    li.innerHTML = '<b>' + it.id + '</b> ' + it.title + ' <span class="tag">' + it.kind + '</span>';
    ul.appendChild(li);
  }
};
$("#btn-save").onclick = async () => {
  const {status, body} = await j("/api/note", {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({note: $("#note").value, at: new Date().toISOString()})
  });
  $("#note-status").textContent = status + " saved " + body.id + " (" + body.bytes + " bytes)";
};
</script>
</body></html>
"""

CSS = """*{box-sizing:border-box}
body{margin:0;min-height:100vh;display:flex;flex-direction:column;font:15px/1.45 system-ui,-apple-system,Segoe UI,Roboto,sans-serif;background:#0f141b;color:#e8edf4}
.bar{display:flex;gap:12px;align-items:center;padding:14px 20px;background:#123a6b;border-bottom:2px solid #1f6feb}
h1{font-size:18px;margin:0}
.sub{margin:0;color:#a9c2e0;font-size:12px}
main{flex:1;display:grid;grid-template-columns:1.25fr 1fr;gap:16px;padding:18px 20px;align-content:start}
.card{background:#161d26;border:1px solid #26303d;border-radius:10px;padding:16px}
label{display:block;font-weight:600;margin-bottom:8px}
.row{display:flex;gap:8px;align-items:flex-start}
input,textarea{flex:1;background:#0d131a;border:1px solid #2b3644;color:#e8edf4;border-radius:7px;padding:9px 11px;font:inherit}
button{background:#222c38;color:#dfe8f3;border:1px solid #33414f;border-radius:7px;padding:9px 13px;font:inherit;cursor:pointer}
button.primary{background:#1f6feb;border-color:#3b82f6;color:#fff}
.hint{color:#93a3b6;font-size:13px;margin:12px 0 6px}
.chip{background:#0d131a;border:1px solid #2b3644;border-radius:20px;padding:2px 9px;font-size:12px;color:#8ee08e}
.results{list-style:none;margin:6px 0 0;padding:0}
.results li{padding:6px 0;border-top:1px solid #202935;font-size:13px}
.results .empty{color:#6b7a8d;border:0}
.tag{background:#23303f;border-radius:5px;padding:1px 6px;font-size:11px;color:#9fb6cf}
footer{padding:10px 20px;color:#6b7a8d;font-size:12px;border-top:1px solid #1b232d}
"""

LOGO = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32">
<rect width="32" height="32" rx="7" fill="#1f6feb"/>
<path d="M9 21l4-10 3 7 3-7 4 10" stroke="#fff" stroke-width="2.4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
</svg>"""

ITEMS = [
    {"id": "INV-1041", "title": "Invoice for the March retainer", "kind": "invoice"},
    {"id": "INV-1042", "title": "Invoice for the April retainer", "kind": "invoice"},
    {"id": "DOC-2201", "title": "Scope notes, Q2", "kind": "doc"},
    {"id": "TKT-3310", "title": "Proxy capture request", "kind": "ticket"},
]


LOGIN_PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>Sign in - Harness Demo Target</title>
<link rel="stylesheet" href="/static/style.css"></head><body>
<header class="bar"><img src="/static/logo.svg" alt="" width="28" height="28">
<div><h1>Sign in</h1><p class="sub">demo account only &middot; demo / demo-pass</p></div></header>
<main><section class="card" style="max-width:520px">
  <label for="user">User</label>
  <div class="row"><input id="user" value="demo"></div>
  <label for="pass" style="margin-top:12px">Password</label>
  <div class="row"><input id="pass" type="password" value="demo-pass"></div>
  <p class="hint">State: <span id="login-status" class="chip">not signed in</span></p>
  <button id="btn-login" class="primary">Sign in</button>
</section></main>
<footer>every request is proxied and captured</footer>
<script>
document.querySelector("#btn-login").onclick = async () => {
  const r = await fetch("/api/login", {
    method: "POST", headers: {"Content-Type": "application/json"},
    body: JSON.stringify({user: document.querySelector("#user").value,
                          pass: document.querySelector("#pass").value})
  });
  const body = await r.json();
  if (r.status === 200) { location.href = "/account"; }
  else { document.querySelector("#login-status").textContent = r.status + " " + body.error; }
};
</script></body></html>"""

ACCOUNT_PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>Account - Harness Demo Target</title>
<link rel="stylesheet" href="/static/style.css"></head><body>
<header class="bar"><img src="/static/logo.svg" alt="" width="28" height="28">
<div><h1>Account</h1><p class="sub">protected page &middot; session cookie required</p></div></header>
<main><section class="card" style="max-width:640px">
  <p class="hint">Session: <span id="whoami" class="chip">signed in as {user}</span></p>
  <p class="hint">This page returned 200 only because the <code>sid</code> cookie was sent.
  Without it the server answers 302 to /login.</p>
  <button id="btn-whoami" class="primary">Call /api/whoami</button>
  <p class="hint">Result: <span id="whoami-result" class="chip">not called</span></p>
</section></main>
<footer>every request is proxied and captured</footer>
<script>
document.querySelector("#btn-whoami").onclick = async () => {
  const r = await fetch("/api/whoami", {cache: "no-store"});
  const b = await r.json();
  document.querySelector("#whoami-result").textContent =
    r.status + " " + (b.user ? "user=" + b.user + " authenticated=" + b.authenticated : b.error);
};
</script></body></html>"""


class Handler(BaseHTTPRequestHandler):
    server_version = "vh-demo/1.0"
    protocol_version = "HTTP/1.1"

    def log_message(self, fmt, *args):  # keep the terminal pane readable
        pass

    # -- helpers ---------------------------------------------------------
    def _send(self, code, body, ctype="application/json; charset=utf-8", extra=None):
        if isinstance(body, str):
            body = body.encode()
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        for k, v in (extra or {}).items():
            self.send_header(k, v)
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(body)

    def _json(self, code, obj, extra=None):
        self._send(code, json.dumps(obj, indent=1), "application/json; charset=utf-8", extra)

    # -- routes ----------------------------------------------------------
    def do_GET(self):
        u = urlparse(self.path)
        if u.path == "/":
            return self._send(200, PAGE, "text/html; charset=utf-8")
        if u.path == "/login":
            return self._send(200, LOGIN_PAGE, "text/html; charset=utf-8")
        if u.path == "/account":
            user = _current_user(self)
            if not user:
                self.send_response(302)
                self.send_header("Location", "/login")
                self.send_header("Content-Length", "0")
                self.send_header("Cache-Control", "no-store")
                self.end_headers()
                return
            return self._send(200, ACCOUNT_PAGE.replace("{user}", user),
                              "text/html; charset=utf-8")
        if u.path == "/api/whoami":
            user = _current_user(self)
            if not user:
                return self._json(401, {"error": "no session"})
            return self._json(200, {"user": user, "authenticated": True})
        if u.path == "/static/style.css":
            return self._send(200, CSS, "text/css; charset=utf-8")
        if u.path == "/static/logo.svg":
            return self._send(200, LOGO, "image/svg+xml")
        if u.path == "/api/status":
            return self._json(200, {
                "status": "ok",
                "build": "hx-2026.12.06",
                "uptime_s": round(time.time() - STARTED, 1),
            })
        if u.path == "/api/search":
            q = (parse_qs(u.query).get("q") or [""])[0].strip().lower()
            hits = [i for i in ITEMS if q and (q in i["title"].lower() or q in i["kind"] or q in i["id"].lower())]
            return self._json(200, {"query": q, "count": len(hits), "items": hits})
        return self._json(404, {"error": "not found", "path": u.path})

    def do_POST(self):
        u = urlparse(self.path)
        n = int(self.headers.get("Content-Length") or 0)
        raw = self.rfile.read(n) if n else b""
        if u.path == "/api/login":
            try:
                payload = json.loads(raw or b"{}")
            except json.JSONDecodeError:
                payload = {}
            if payload.get("user") == DEMO_USER and payload.get("pass") == DEMO_PASS:
                sid = uuid.uuid4().hex
                SESSIONS[sid] = DEMO_USER
                _save_sessions()
                return self._json(200, {"ok": True, "user": DEMO_USER},
                                  extra={"Set-Cookie": f"sid={sid}; Path=/; HttpOnly; SameSite=Lax"})
            return self._json(401, {"error": "bad credentials"})
        if u.path == "/api/note":
            return self._json(200, {
                "saved": True,
                "id": "note-" + uuid.uuid4().hex[:8],
                "bytes": len(raw),
            })
        return self._json(404, {"error": "not found", "path": u.path})


def start_server(port=0, host="127.0.0.1", tls=None):
    """Start the demo site on a background thread. Returns (server, port).

    tls=(cert_path, key_path) serves the same site over HTTPS.
    """
    httpd = ThreadingHTTPServer((host, port), Handler)
    if tls:
        ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
        ctx.load_cert_chain(tls[0], tls[1])
        httpd.socket = ctx.wrap_socket(httpd.socket, server_side=True)
    httpd.daemon_threads = True
    t = threading.Thread(target=httpd.serve_forever, daemon=True)
    t.start()
    return httpd, httpd.server_address[1]


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=8099)
    a = ap.parse_args()
    srv, port = start_server(a.port)
    print(f"demo target on http://127.0.0.1:{port}/", flush=True)
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        srv.shutdown()
