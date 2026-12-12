#!/usr/bin/env python3
"""oauth_lab.py - a local OAuth2/OIDC identity provider with a known-good and a
known-vulnerable profile, plus a client callback, for calibrating oauth_harness.py.

  oauth_lab.py serve --profile good --port 9200 --client-port 9100
  oauth_lab.py serve --profile bad  --port 9201 --client-port 9101

Vulnerabilities the "bad" profile carries:
  - redirect_uri matched by substring, so path traversal and a client open-redirect
    both pass validation
  - state not required
  - PKCE plain accepted, and a code issued with a challenge can be redeemed without
    a verifier
  - scope and audience escalation honoured at the token endpoint
"""
import argparse, base64, hashlib, hmac, json, secrets, threading, time
import urllib.parse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

SECRET = b"local-dev-secret"
CLIENT_ID = "client-app"


def b64u(b):
    return base64.urlsafe_b64encode(b).rstrip(b"=").decode()


def sign(payload):
    h = b64u(json.dumps({"alg": "HS256", "typ": "JWT"}).encode())
    p = b64u(json.dumps(payload).encode())
    s = b64u(hmac.new(SECRET, ("%s.%s" % (h, p)).encode(), hashlib.sha256).digest())
    return "%s.%s.%s" % (h, p, s)


CODES = {}


class IdP(BaseHTTPRequestHandler):
    profile = "good"
    client_redirect = ""
    def log_message(self, *a):
        pass

    def _json(self, obj, code=200):
        body = json.dumps(obj).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _redirect(self, loc):
        self.send_response(302)
        self.send_header("Location", loc)
        self.end_headers()

    def _err(self, err, desc):
        self.send_response(400)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps({"error": err, "error_description": desc}).encode())

    def do_GET(self):
        u = urllib.parse.urlparse(self.path)
        q = dict(urllib.parse.parse_qsl(u.query))
        if u.path == "/authorize":
            return self.authorize(q)
        if u.path == "/whoami":
            return self.whoami()
        self.send_response(404)
        self.end_headers()

    def do_POST(self):
        u = urllib.parse.urlparse(self.path)
        n = int(self.headers.get("Content-Length") or 0)
        form = dict(urllib.parse.parse_qsl(self.rfile.read(n).decode()))
        if u.path == "/token":
            return self.token(form)
        self.send_response(404)
        self.end_headers()

    # ---- authorization endpoint ----
    def authorize(self, q):
        bad = self.profile == "bad"
        redirect_uri = q.get("redirect_uri", "")
        if not redirect_uri:
            return self._err("invalid_request", "redirect_uri missing")
        if bad:
            ok = self.client_redirect in redirect_uri      # substring match: traversal + open redirect pass
        else:
            ok = redirect_uri == self.client_redirect
        if not ok:
            return self._err("invalid_request", "redirect_uri not registered")

        if "state" not in q and not bad:
            return self._err("invalid_request", "state required")

        method = q.get("code_challenge_method")
        challenge = q.get("code_challenge")
        if not bad:
            if method != "S256" or not challenge:
                return self._err("invalid_request", "PKCE with S256 required")
        elif method == "plain" and not challenge:
            return self._err("invalid_request", "plain without challenge")

        code = secrets.token_urlsafe(12)
        CODES[code] = {"redirect_uri": redirect_uri, "challenge": challenge,
                       "method": method, "scope": q.get("scope", "read")}
        sep = "&" if "?" in redirect_uri else "?"
        loc = "%s%scode=%s" % (redirect_uri, sep, code)
        if q.get("state"):
            loc += "&state=" + urllib.parse.quote(q["state"])
        return self._redirect(loc)

    # ---- token endpoint ----
    def token(self, form):
        bad = self.profile == "bad"
        rec = CODES.pop(form.get("code", ""), None)
        if not rec:
            return self._json({"error": "invalid_grant"}, 400)
        verifier = form.get("code_verifier")
        if rec["challenge"]:
            if verifier:
                calc = (b64u(hashlib.sha256(verifier.encode()).digest())
                        if rec["method"] == "S256" else verifier)
                if calc != rec["challenge"] and not bad:
                    return self._json({"error": "invalid_grant", "error_description": "pkce mismatch"}, 400)
            elif not bad:
                return self._json({"error": "invalid_grant", "error_description": "code_verifier required"}, 400)
        req_scope = form.get("scope") or rec["scope"]
        if not bad and req_scope != rec["scope"]:
            return self._json({"error": "invalid_scope"}, 400)
        aud = form.get("audience", "api://read")
        if not bad and aud != "api://read":
            return self._json({"error": "invalid_target"}, 400)
        now = int(time.time())
        at = sign({"sub": "alice", "aud": aud, "scope": req_scope, "iss": "local-idp",
                   "exp": now + 600, "jti": secrets.token_hex(4)})
        it = sign({"sub": "alice", "aud": CLIENT_ID, "iss": "local-idp", "exp": now + 600})
        return self._json({"access_token": at, "id_token": it, "token_type": "Bearer",
                           "expires_in": 600, "scope": req_scope})

    def whoami(self):
        auth = self.headers.get("Authorization", "")
        return self._json({"authorization": auth[:24] + "..." if auth else ""})


class Client(BaseHTTPRequestHandler):
    """Client callback. /callback?next=... is an open redirect, which is what makes
    the redirect_uri bypass meaningful on the client side."""
    def log_message(self, *a):
        pass

    def do_GET(self):
        u = urllib.parse.urlparse(self.path)
        q = dict(urllib.parse.parse_qsl(u.query))
        if u.path == "/callback":
            if q.get("next"):
                self.send_response(302)
                self.send_header("Location", q["next"])
                self.end_headers()
                return
            self.send_response(200)
            self.send_header("Content-Type", "text/plain")
            self.end_headers()
            self.wfile.write(b"client: logged in")
            return
        self.send_response(404)
        self.end_headers()


def serve(profile, port, client_port):
    IdP.profile = profile
    IdP.client_redirect = "http://127.0.0.1:%d/callback" % client_port
    idp = ThreadingHTTPServer(("127.0.0.1", port), IdP)
    cli = ThreadingHTTPServer(("127.0.0.1", client_port), Client)
    threading.Thread(target=cli.serve_forever, daemon=True).start()
    print("idp profile=%s on http://127.0.0.1:%d, client on http://127.0.0.1:%d"
          % (profile, port, client_port), flush=True)
    idp.serve_forever()


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("serve")
    s.add_argument("--profile", choices=["good", "bad"], required=True)
    s.add_argument("--port", type=int, default=9200)
    s.add_argument("--client-port", type=int, default=9100)
    a = ap.parse_args()
    if a.cmd == "serve":
        serve(a.profile, a.port, a.client_port)
