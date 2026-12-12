---
name: jwt-session
description: Use when a session is a JWT - a three-part token in a cookie, an Authorization header or browser storage - and the question is whether the verifier trusts what the token says about itself.
triggers: [jwt, bearer, session token, jwks, kid, jku, alg, next-auth, id_token, access_token]
class: [axis gap: auth and authz; C5, C36]
owner: AT-06 class knowledge
used-by: closer, web-front
feeds: [_knowledge/classes/knowledge/ACCOUNT-TOKEN-LIFECYCLE.md, _shared/EVIDENCE-STANDARD.md, playbooks/edge-vs-app.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/api-contract-first.md, playbooks/idor-object-level.md]
---

# jwt-session

## WHEN TO USE

- A session is a token with three dot-separated segments, in a cookie (`next-auth.session-token`), an `Authorization:
  Bearer` header, or browser storage.
- A login or code-verification flow returns a token and a `jwks.json`, `/.well-known/jwks.json` or a key id is reachable.
- The application is a Next.js front with a hosted identity provider behind it, or a SPA whose token lives in
  `localStorage` (the storefront row on this estate: `_knowledge/spartacus/PRIMITIVES.md` row 26).
- You are about to test account takeover and the session mechanism is the shortest path to it.

## THE PRIMITIVE

A JWT carries its own verification parameters in its header, and the verifier reads them from the token. `alg` names the
algorithm; if the verifier does not pin it, a token that says `HS256` can be verified with a public key the attacker
already holds, because the RSA public key is a valid HMAC secret. `jku` and `jwk` name a key set to fetch; if the verifier
fetches from the URL the token names, the attacker supplies the key. `kid` names which key to use; if it is used to build
a filesystem path or a query, it is an injection point.

The second half is that signature validity is not session validity. A verifier that checks only the signature and `exp`
accepts a token after logout, after a password change, and after the account is disabled, because nothing server-side was
ever consulted. That is a different finding from a forged token and it is filed differently.

The third half is where the token lives. A token in `localStorage` is readable by any script on the origin, so one XSS is
account takeover with no further work; that is an XSS finding whose impact is set by this one.

## THE REAL CASE

**CVE-2020-26511, WordPress + Microsoft Office 365 / Azure AD Login (wpo365-login) below 11.7**: the plugin does not
correctly verify JWT signatures, "allowing attackers to forge tokens and bypass authentication and authorisation checks".
Reported by Philip Åkesson (Truesec), fixed in 11.7. Read at
https://wpscan.com/vulnerability/c0433e94-3bcc-438a-9369-2607aec8b067/

The two library records behind it are the reason the case is not an isolated plugin bug, and both name the exact condition:

- **GHSA-qwph-4952-7xr6, node-jsonwebtoken up to 8.5.1, patched 9.0.0**: in `jwt.verify()`, a token with no signature, no
  `algorithms` option and a falsy secret or key defaults to the `none` algorithm and the verification is bypassed. Read at
  https://github.com/auth0/node-jsonwebtoken/security/advisories/GHSA-qwph-4952-7xr6
- **GHSA-h533-5v22-8vcp, firebase/php-jwt below 2.0.0**: the `none` algorithm is treated as valid on tokens, listed
  alongside node-jsonwebtoken, pyjwt and namshi/jose as the same defect. Read at
  https://github.com/advisories/GHSA-H533-5V22-8VCP

The three together give the test its order. The plugin case says a WordPress host's SSO plugin is a real JWT verifier on
this estate's own platform. The library cases say the failure is a default, so the version and the call site matter more
than the payload: `algorithms` not pinned, and a falsy key, are the two conditions to read for before sending anything.

## THE TEST

1. Decode before you touch it, and record the header and the claims that matter:
   `jwt_tool <token> -d` or `python3 -c "import base64,json,sys; t=sys.argv[1].split('.')[0]; print(json.loads(base64.urlsafe_b64decode(t+'='*(-len(t)%4))))" <token>`
   Record `alg`, `kid`, `jku`, `iss`, `aud`, `exp`, and the claim that names the user.
2. Control first: replay the untouched token against a route that requires it. Record status and body. Every later arm is
   read against this one.
3. `alg:none`: strip the signature and try the case variants a parser might accept, because the check is often a string
   comparison: `none`, `None`, `NONE`. Send each.
4. Algorithm confusion: fetch the public key the verifier uses (the `jwks.json`, a published certificate, or the `jku` the
   token itself names), then sign an `HS256` token with that PEM as the HMAC secret:
   `jwt_tool <token> -X k -pk public.pem -I -pc sub -pv <other-user>`
5. `jku` injection: host a JWKS at a URL you control, with the same `kid` the server expects, set `jku` to it, sign with
   your own key, send.
6. `kid` traversal and injection: `kid` set to `../../../../../../../dev/null` with the token signed using an empty string
   as the key; then a `kid` carrying a quote to test whether it reaches a query.
7. Claim tampering without re-signing: change `sub`, `role` or the user id and keep the original signature. This must be
   refused. If it is not, the verifier is not verifying, and that is a bigger finding than any of the above.
8. Expiry and revocation: send with `exp` in the past, with `exp` removed, then log out and replay the token from step 2,
   then change the password and replay it again. A token that survives the change meant to kill it is a finding of its own.
9. Locate the token: cookie with `HttpOnly` and `Secure`, or `localStorage`. If it is script-readable, the class is XSS and
   this file's contribution is the impact sentence, not the test.

**Artifact the attempt carries.** The decoded header and claims, the untouched-token control, the one forged arm that was
accepted, and what the forged session reached, with the verifier's own error quoted for every arm that was refused.

**Stop condition.** One forged token, reaching one route, on an account you created. Do not use a forged token to read
another user's data, do not leave it valid, and state in the artifact what the token reached: a route that returns nothing
is not a takeover and is written as a note.

## THE CONTROL

What a positive answer looks like through the sanctioned path:

- **The untouched token works.** Step 2 answers 200 with the caller's own data, in the same minute as the forged arm. A
  forged token accepted while the real one is refused proves nothing about forgery.
- **The verifier refuses in its own voice.** An invalid signature answers the application's `401` with its own error body,
  not an edge page. Run `playbooks/edge-vs-app.md` before reading any refusal.
- **The key the server publishes is the key it uses.** The `jwks.json` names a `kid` the verifier accepts; a token signed
  by that key but carrying a different `sub` is refused. That is the check that separates "the signature is verified" from
  "the claims are trusted".
- **The forged session reaches something.** State what the forged token reaches: a read of another account's data, an
  admin route, or nothing. `alg:none` accepted on a route that returns an empty body is not a takeover.

## FALSE POSITIVES

- **A forged token accepted by an endpoint that needs no authentication at all.** Test the same route with no token first.
- **An edge 403 read as a verifier refusal.** The estate has already mistaken its own user-agent for a closed route twice.
- **`alg:none` accepted but the session reaches nothing.** Rank what it reaches, or do not file it.
- **A precondition mistaken for a bypass.** The disclosed 8x8 case needed knowledge of a target's non-enumerable UUID *and*
  an active server-side session for that user before forged tokens were accepted [S5]. That is a real finding with a real
  precondition; filing it as a free authentication bypass overstates it and gets it triaged down.
- **Clock skew.** An expired token accepted inside a small leeway is normal; a leeway of hours is not.
- **A published default secret on a development build.** Check the build before filing.
- **A token in a URL or a referrer.** That is a disclosure class of its own.
- **A script-readable token with no XSS.** The storage is a precondition, not a finding, until something executes.

## WHAT IT PAYS

Authentication bypass to every route the token authorises, which on a clinical front means patient records and on a
storefront means the whole account. Rank it above object-level bugs when the bypass is unconditional, and below them when
it needs a session that is already authenticated as the victim.

## BENCHMARK

Accepted:

- The header and claims decoded, with `alg`, `kid`, `jku`, `iss`, `aud`, `exp` and the user claim named.
- The untouched-token control and the accepted forged arm, in the same minute, against the same route.
- What the forged token reached, named, with the response.
- The verifier's own refusal quoted for the arms that failed, so the reviewer can see the application answered.
- The revocation answers: logout, password change, expiry, one line each.

Rejected:

- A forged token accepted by a route that needs no authentication, with no no-token control.
- `alg:none` accepted where the session reaches nothing, filed as takeover.
- A signature bypass that needs the victim's UUID and an active session, filed as unconditional.
- An edge 403 read as the verifier refusing.
- A script-readable token filed without the XSS that reads it.

## SOURCES

- [S1] https://portswigger.net/web-security/jwt - JWT attacks: how design issues and flawed handling of JWTs break
  authentication, session management and access control, with the header-parameter injection family. The structure of
  THE TEST and the reason the header is the attack surface.
- [S2] https://portswigger.net/web-security/jwt/algorithm-confusion - Algorithm confusion attacks: forcing the server to
  verify with an algorithm other than the intended one, including the symmetric/asymmetric key confusion that makes an
  RSA public key a valid HMAC secret. The mechanism behind step 4.
- [S3] https://portswigger.net/web-security/jwt/lab-jwt-authentication-bypass-via-jku-header-injection - Lab: JWT
  authentication bypass via `jku` header injection: the server supports `jku` and fails to check that the URL is trusted
  before fetching the key. Step 5.
- [S4] https://portswigger.net/web-security/jwt/lab-jwt-authentication-bypass-via-kid-header-path-traversal - Lab: JWT
  authentication bypass via `kid` header path traversal: the server uses `kid` to fetch the key from its filesystem. Step 6.
- [S5] https://hackerone.com/reports/3800870 - HackerOne disclosed report #3800870 (8x8): the v1 API verifier did not
  enforce algorithm pinning and accepted HS256 tokens signed with the RSA public key as the HMAC secret; exploitation
  required a target user's non-enumerable UUID and an active server-side session. The precondition that keeps this honest.
- [I] Estate surface: the storefront keeps its access token in browser storage rather than an `HttpOnly` cookie
  (`_knowledge/spartacus/PRIMITIVES.md` row 26), and the clinical front is a Next.js app whose login is a six-digit mailed
  code (`programmes/superdrug/SYSTEM-MAP.md` row I10), so the session cookie is the thing to decode first.
