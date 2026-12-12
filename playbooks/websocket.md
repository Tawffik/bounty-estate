---
name: websocket
description: Use when a page opens a WebSocket or a socket.io connection, and the question is what authenticated the handshake and what authorized each message, because a socket carries the browser's cookies across origins and never meets a CORS preflight.
triggers: [websocket, ws, wss, socket.io, upgrade, 101 switching protocols, origin check, CSWSH, realtime, push channel]
class: [axis gap: API and mobile; CWE-1385 and CWE-306 nearest]
owner: AT-06 class knowledge
used-by: api, web-front
feeds: [playbooks/csrf.md, playbooks/idor-object-level.md, playbooks/cors-misconfiguration.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/dom-xss.md]
---

# websocket

A WebSocket handshake is an HTTP request that carries the browser's cookies, and the browser does not apply the
same-origin policy to it: any page can open a socket to any host, and the server has to check `Origin` itself. After the
`101`, every frame is a request with no method, no path and no anti-CSRF token, so whatever the handshake authenticated is
the identity for the life of the connection. This file is the two questions that follow: what authenticated the handshake,
and what authorized each message.

## WHEN TO USE

- A page that opens `new WebSocket(...)`, `io(...)`, an `EventSource`, or an `Upgrade: websocket` request.
- A socket that streams per-user data: locations, messages, order status, prices, balances.
- A socket that accepts commands: subscribe, cancel, transfer, mark-read, admin actions.
- A single-sign-on or session cookie that the socket relies on, with no token in the first frame.
- A reverse proxy, CDN or API gateway in front of the socket, which decides what `Origin` the server actually sees.

## THE PRIMITIVE

Two decisions, made in two different places, and a lane that checks only the first will file a false negative.

**The handshake.** The browser sends the page's cookies and an `Origin` header. The server must compare `Origin` to the
hosts it serves. Where it does not, any page on the internet opens a socket in the victim's name and reads the response,
which is cross-site WebSocket hijacking: there is no preflight, no CORS response to get wrong, and nothing the browser will
block. Where the socket is unauthenticated at handshake and waits for a token in the first frame, the `Origin` check still
matters, because the question becomes whether an attacker's page can obtain that token.

**The frames.** The connection carries one identity for its life. Where the server trusts an object identifier in a frame
without checking it against that identity, the socket is an object-level authorization surface with no route, no method and
no CSRF token, which is why it is missed: the class skills for IDOR and BFLA are written about HTTP.

## THE REAL CASE

**GHSA-69x6-wcx2-vghp, Traccar before 6.12.0**: "The Traccar GPS tracking system (all versions tested, up to latest)
contains a critical Cross-Site WebSocket Hijacking (CSWSH) vulnerability in the `/api/socket` endpoint. The application
fails to validate the `Origin` header during the WebSocket handshake. This allows a remote attacker to bypass the Same
Origin Policy (SOP) and establish a full-duplex WebSocket connection using a legitimate user's credentials (JSESSIONID)."
CWE-1385, published by the project's maintainer. Read at
https://github.com/traccar/traccar/security/advisories/GHSA-69x6-wcx2-vghp

The record's proof of concept is the whole test in four lines: log in, open `/api/socket`, change the `Origin` header to an
arbitrary external domain, forward. The server answers `101 Switching Protocols` and "immediately after the handshake, the
server begins streaming sensitive real-time location data to the attacker." A lane does not need a browser to run this arm
and does not need a victim's page: the handshake is a request, and the `Origin` header is the variable.

## THE TEST

1. Find the sockets before testing anything: `new WebSocket`, `io(`, `wss://`, `EventSource` and `Upgrade: websocket` in
   the bundle and the mobile app, and the server's own upgrade routes where they are visible in a response header.
2. Baseline: the handshake with the correct `Origin`, carrying the session cookie, from a page you control on the real
   origin. Record the `101`, the request headers, the negotiated subprotocol and compression, and the first frame's shape.
3. Origin arm, the case's arm: the same handshake with `Origin: https://zqx7.example`, and again with no `Origin` header at
   all, holding the same cookies. A `101` on either is the class; the control is a server that refuses the upgrade.
4. Credential arm: the same handshake with no cookies. A `101` without credentials is a different finding, an
   unauthenticated socket, and it decides what the Origin arm means.
5. Frame arm, with two accounts you own: on your own socket, send a frame naming the other account's object identifier. The
   connection's identity is the control; if the server acts on the object, the socket's authorization is per-connection and
   not per-object, which is `playbooks/idor-object-level.md` with the transport changed.
6. Proxy arm, only where a CDN or gateway sits in front: send a second `Origin` header, a `null` origin, and an origin with
   a port or a trailing dot, and record which value the application saw. The edge's rewrite decides what the application's
   check is comparing against.
7. Stop at one frame delivered to a socket you opened from an origin you control, or one action the frame performed.

**Artifact the attempt carries.** The handshake request with its `Origin`, the `101` response, and one frame showing the
data or the action, beside the control handshake that was refused.

**Stop condition.** One socket, opened from an origin you control, against an account you own, and one frame read or one
action taken. Never read a real user's stream and never send a command that changes another user's state; where the only
socket carries a real user's data, stop at the `101` and write the finding from the handshake alone.

## THE CONTROL

- **The correct-`Origin` handshake.** `101`, the first frame, the identity it carries. That is the working connection and
  every arm is compared against it.
- **A server that refuses the foreign `Origin`.** The positive answer, and the common one on a maintained product.
- **The no-cookie handshake.** Separates "the socket trusts any origin" from "the socket trusts no one".
- **Your own frame with your own object identifier.** Proves the frame path works before the foreign identifier means
  anything.
- **The upgrade refused with `403` or `400`.** A refusal is a result: it says the check exists, and the finding moves to
  the frames.

## FALSE POSITIVES

- **A `101` whose first frame must be an auth message.** That is a design, not a finding, and the question becomes whether
  an attacker's page can obtain that token. Test that before calling the socket closed or open.
- **An `Origin` echoed into a response header without a `101`.** The upgrade did not happen.
- **A socket that streams only public data.** Read one frame as an anonymous caller first.
- **A `null` origin refused from a `file://` page.** The check working.
- **A socket that accepts the foreign `Origin` but closes on the first unauthenticated frame.** The handshake is not the
  credential; the close is the control.
- **A frame that names an object and gets an empty result.** The server filtered it; that is the authorization working.
- **A socket behind an authenticating proxy that rejects the upgrade before the application sees it.** An estate fact, not
  a negative: name the proxy.

## WHAT IT PAYS

A live stream of another user's data is the cleanest version and pays on its own: Traccar's is real-time location, which is
personal data at the top of most programmes' severity tables. A socket that also accepts commands pays more, because the
frame becomes a state change with no CSRF token in front of it. The Origin arm is cheap to run, needs no victim, and is
one of the few classes where a single request with a changed header is the whole finding.

## BENCHMARK

Accepted:

- The handshake with the foreign `Origin`, the `101`, and one frame showing the data or the action.
- The control handshake that was refused, or the correct-origin baseline.
- The identity the socket carried, named: a session cookie, a token in a frame, or nothing.
- For the frame arm, the two accounts and the identifier that should have been refused.

Rejected:

- The `Origin` header reflected, with no `101`.
- A socket that requires a token frame first, with no path to the token.
- A socket carrying public data.
- A frame arm with one account.
- A CSWSH claim with no frame, on a socket that closes on the first unauthenticated message.

## SOURCES

- [S1] https://github.com/traccar/traccar/security/advisories/GHSA-69x6-wcx2-vghp - Traccar before 6.12.0, `/api/socket`
  accepts an arbitrary `Origin` and streams real-time location data under the victim's `JSESSIONID`; CWE-1385, published by
  the maintainer. Steps 3 and 4 and the artifact line.
- [S2] https://portswigger.net/web-security/websockets - the handshake and frame model, and why the same-origin policy does
  not apply to a socket, which is the primitive this file is built on.
- [S3] https://wstg.owasp.org/latest/ - the WebSocket testing section behind step 6's proxy arms.
- [I] Estate: the storefront's realtime channels were not enumerated as of 2026-12-10, so this class is unmeasured on this
  estate rather than absent. The first request is step 1's bundle search on `www.superdrug.com` and `app.superdrug.com`,
  which is a read and needs no account.
