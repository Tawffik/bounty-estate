#!/usr/bin/env python3
"""oauth_harness.py - four OAuth2/OIDC checks with no Burp, calibrated on a local IdP.

  oauth_harness.py --idp http://127.0.0.1:9200 --client http://127.0.0.1:9100
  oauth_harness.py --idp http://127.0.0.1:9201 --client http://127.0.0.1:9101 --proxy http://127.0.0.1:8085

Checks:
  1. redirect_uri: path traversal, client open-redirect, and a foreign host
  2. state: authorization request accepted without state
  3. PKCE: plain challenge accepted, and code redeemed with no verifier (downgrade)
  4. scope/audience: token endpoint honours an escalated scope and audience

Exit code 0 always; the point is the table. A harness that flags everything is
worthless, so run it against a known-good IdP as well as a known-bad one.
"""
import argparse, base64, hashlib, json, secrets, urllib.error, urllib.parse, urllib.request

CLIENT_ID = "client-app"


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def _open(req, proxy, timeout=6):
    handlers = [NoRedirect()]
    if proxy:
        handlers.append(urllib.request.ProxyHandler({"http": proxy, "https": proxy}))
    op = urllib.request.build_opener(*handlers)
    try:
        r = op.open(req, timeout=timeout)
        return r.status, dict(r.headers), r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, dict(e.headers), e.read().decode("utf-8", "replace")
    except Exception as e:
        return 0, {}, str(e)


def get(url, proxy=None):
    return _open(urllib.request.Request(url), proxy)


def post(url, form, proxy=None):
    data = urllib.parse.urlencode(form).encode()
    return _open(urllib.request.Request(url, data=data,
                 headers={"Content-Type": "application/x-www-form-urlencoded"}), proxy)


def b64u(b):
    return base64.urlsafe_b64encode(b).rstrip(b"=").decode()


def authorize(idp, redirect_uri, state="st", challenge=None, method="S256", scope="read"):
    q = {"response_type": "code", "client_id": CLIENT_ID,
         "redirect_uri": redirect_uri, "scope": scope}
    if state is not None:
        q["state"] = state
    if challenge:
        q["code_challenge"] = challenge
        q["code_challenge_method"] = method
    return idp + "/authorize?" + urllib.parse.urlencode(q)


def code_from(status, headers):
    loc = headers.get("Location", "")
    if status == 302 and "code=" in loc:
        return urllib.parse.parse_qs(urllib.parse.urlparse(loc).query).get("code", [None])[0], loc
    return None, loc


def fresh_code(idp, client, proxy=None):
    verifier = secrets.token_urlsafe(32)
    challenge = b64u(hashlib.sha256(verifier.encode()).digest())
    st, hd, _ = get(authorize(idp, client + "/callback", challenge=challenge), proxy)
    code, _ = code_from(st, hd)
    return code, verifier


def check_redirect_uri(idp, client, proxy):
    payloads = [
        (client + "/callback/../../evil", "path traversal"),
        (client + "/callback?next=https://evil.example/pwn", "client open redirect"),
        ("https://evil.example/callback", "foreign host"),
    ]
    hits = []
    for uri, label in payloads:
        st, hd, _ = get(authorize(idp, uri), proxy)
        code, loc = code_from(st, hd)
        if code:
            hits.append("%s -> %s" % (label, loc.split("?")[0]))
    return bool(hits), "; ".join(hits) or "all three rejected"


def check_state(idp, client, proxy):
    st, hd, body = get(authorize(idp, client + "/callback", state=None,
                                 challenge=b64u(hashlib.sha256(b"v").digest())), proxy)
    code, loc = code_from(st, hd)
    if code:
        return True, "authorization accepted with no state: %s" % loc
    return False, "rejected: %s" % (body[:60] or st)


def check_pkce(idp, client, proxy):
    hits = []
    verifier = secrets.token_urlsafe(16)
    st, hd, _ = get(authorize(idp, client + "/callback", challenge=verifier, method="plain"), proxy)
    code, _ = code_from(st, hd)
    if code:
        hits.append("plain challenge accepted")
    code2, _v2 = fresh_code(idp, client, proxy)
    if code2:
        st2, _, body2 = post(idp + "/token", {"grant_type": "authorization_code", "code": code2,
                                             "client_id": CLIENT_ID,
                                             "redirect_uri": client + "/callback"}, proxy)
        if st2 == 200 and "access_token" in body2:
            hits.append("code redeemed with no code_verifier (PKCE downgrade)")
    return bool(hits), "; ".join(hits) or "plain rejected and verifier enforced"


def check_scope_aud(idp, client, proxy):
    code, verifier = fresh_code(idp, client, proxy)
    if not code:
        return False, "could not obtain a code to test with"
    st, _, body = post(idp + "/token", {"grant_type": "authorization_code", "code": code,
                                       "client_id": CLIENT_ID, "code_verifier": verifier,
                                       "redirect_uri": client + "/callback",
                                       "scope": "read admin", "audience": "api://admin"}, proxy)
    if st != 200:
        return False, "token endpoint refused escalation (%s)" % body[:60]
    try:
        tok = json.loads(body)
    except Exception:
        return False, "unparseable token response"
    claims = json.loads(base64.urlsafe_b64decode(tok["access_token"].split(".")[1] + "=="))
    if "admin" in claims.get("scope", "") or "admin" in claims.get("aud", ""):
        return True, "escalated token minted: scope=%r aud=%r" % (claims.get("scope"), claims.get("aud"))
    return False, "token kept scope=%r aud=%r" % (claims.get("scope"), claims.get("aud"))


CHECKS = [("redirect_uri", check_redirect_uri), ("state", check_state),
          ("pkce", check_pkce), ("scope/audience", check_scope_aud)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--idp", required=True)
    ap.add_argument("--client", required=True)
    ap.add_argument("--proxy", default=None)
    a = ap.parse_args()
    vuln = 0
    print("target idp=%s client=%s" % (a.idp, a.client))
    for name, fn in CHECKS:
        try:
            bad, evidence = fn(a.idp, a.client, a.proxy)
        except Exception as e:
            bad, evidence = False, "check error: %r" % e
        vuln += 1 if bad else 0
        print("  %-14s %-11s %s" % (name, "VULNERABLE" if bad else "ok", evidence))
    print("  -> %d/%d checks vulnerable" % (vuln, len(CHECKS)))


if __name__ == "__main__":
    main()
