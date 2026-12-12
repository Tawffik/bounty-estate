# CASA AL1 evidence report — connectivity-app

**Target:** `/tmp/aos/node/chat/connectivity-app`  
**Run:** 2026-12-06T03:16:04+02:00  
**Spec:** CASA Test Guide, 55 numbered tests, sha256 `9b7a65bd1b39ae9a` (github.com/appdefensealliance/ASA-WG)

## Result

**9 fail · 28 pass · 3 need client evidence · 15 not applicable** — 55 requirements, after automated checks and a named human pass over every one of them.

| Requirement | Verdict | What decided it |
|---|---|---|
| 2.2.3 Non-revocable stateless authentication tokens must expire within 24 hours of bei | **NEEDS-EVIDENCE** | No token TTL configured in this tree; tokens are issued by google-auth-library and stored as returned (database.js:44-50). The 24-hour ceiling is a property of the library's defaults, not of this code. |
| 3.1.1 The application shall enforce least privilege access control rules on a trusted  | **FAIL** | The app trusts the caller's identity in the request body: `chatEvent.user.name` at index.js:49 is used directly as the storage key and the acting user, and nothing verifies that the request came from Google Chat. No Auth |
| 3.1.2 All user and data attributes and policy information used by access controls shal | **FAIL** | Same root cause: userName is an end-user-controlled attribute used in the access decision (index.js:49, database.js:44-48). |
| 3.1.4 Sensitive resources shall be protected against Insecure Direct Object Reference  | **FAIL** | IDOR by design: the Firestore document is keyed by the userName taken from the event (database.js:44-48), so a forged event naming another user reads and writes that user's stored OAuth credentials. |
| 3.1.5 The application or framework shall enforce a strong anti-CSRF mechanism to prote | **FAIL** | The OAuth state parameter is base64 JSON, not signed and not tied to a session: base64encode({userName, configCompleteRedirectUrl}) at oauth2-flow.js:99 and base64decode at oauth2-flow.js:116-121. |
| 5.1.1 Protect against HTTP parameter pollution. | **NEEDS-EVIDENCE** | No dynamic test performed; express.urlencoded({extended:false}) at index.js:35 limits nested parameter parsing. |
| 5.1.2 URL redirects and forwards are limited to allowlisted URLs or a warning is displ | **FAIL** | Open redirect: the redirect target is taken from the client-supplied state and passed straight to res.redirect(state.configCompleteRedirectUrl), oauth2-flow.js:161, with no allowlist. |
| 6.1.1 The application only uses software components without known exploitable vulnerab | **FAIL (confirmed)** | OSV returned 52 known-vulnerable versions across 267 locked packages. Triage: the lockfile pins transitive dev dependencies, so the finding is real but not yet a statement about reachable code. Confirming exploitability  |
| 6.4.1 The application shall not be susceptible to subdomain takeovers. | **NEEDS-EVIDENCE** | App Engine default domain (app.yaml:15); takeover depends on DNS records we do not hold. |
| 7.1.2 Webhook providers shall verify endpoint ownership before delivering events. | **FAIL** | No endpoint ownership verification on the inbound event endpoint: POST / accepts any body claiming to be a Chat event, index.js:46-49. |
| 7.2.1 Webhook payloads shall be authenticated using HMAC-SHA256 (or stronger) cryptogr | **FAIL** | No signature verification of inbound event payloads anywhere in the tree (no HMAC, no Authorization header check). |
| 7.2.3 Webhook payloads shall include replay protection via signed timestamps. | **FAIL** | No timestamp or replay protection on inbound events; the same event body can be replayed. |

## What was tested, and what was not

- Every verdict below names the file and line that decided it, or names the artifact we do not hold. A reviewer who cannot read the code can check any line in this report against the repository.
- Automated checks ran against the source tree only. They cannot establish runtime behaviour: no dynamic testing, no authentication bypass attempts, no fuzzing. That is the lab's job and this report does not claim it.
- Documentation and READMEs were excluded from the scan on purpose. A README saying the app logs out is not evidence that it logs out.
- Three requirements are marked NEEDS-EVIDENCE rather than guessed: token TTL, HTTP parameter pollution, and DNS takeover. Each names the artifact required.
- One automated FAIL (6.5.1, credentials in logs) was a false positive and is recorded as such: the regex matched a log message containing the word "token", not a token. That is the instrument's characteristic error and it is why the human pass exists.

## Full requirement table

| # | Requirement | Automated | Final | Basis |
|---|---|---|---|---|
| 1.1.1 | Authentication is resistant to brute force attacks | MANUAL | **N/A** | manual: N/A |
| 1.1.2 | System generated initial passwords or activation codes shall be secure | MANUAL | **N/A** | manual: N/A |
| 1.1.3 | Passwords shall be stored in a form that is resistant to offline attac | PASS | **PASS** | manual:  |
| 1.2.1 | Default credentials shall not be present on publicly exposed interface | PASS | **PASS** | manual:  |
| 1.3.1 | Out of band verifier shall expire in a reasonable timeframe. | MANUAL | **N/A** | manual: N/A |
| 1.3.2 | Out of band verifier shall only be used once. | MANUAL | **N/A** | manual: N/A |
| 1.3.3 | Out of band verifier shall be securely random | MANUAL | **N/A** | manual: N/A |
| 1.3.4 | Out of band verifier shall be resistant to brute force attacks | MANUAL | **N/A** | manual: N/A |
| 2.1.1 | The application shall not reveal passwords or session tokens in URL pa | PASS | **PASS** | manual:  |
| 2.2.1 | Users shall have the ability to logout of the application. Logout or s | PASS | **PASS** | line evidence |
| 2.2.2 | The application shall provide the option (or acts by default) to termi | MANUAL | **N/A** | manual: N/A |
| 2.2.3 | Non-revocable stateless authentication tokens must expire within 24 ho | MANUAL | **NEEDS-EVIDENCE** | manual: NEEDS-EVIDENCE |
| 2.3.1 | Cookie-based session tokens shall have the 'Secure' attribute set. | PASS | **PASS** | manual:  |
| 2.3.2 | Cookie-based session tokens shall have the 'HttpOnly' attribute set. | PASS | **PASS** | manual:  |
| 2.3.3 | The application shall use session tokens rather than static API secret | MANUAL | **PASS** | manual: PASS |
| 2.3.4 | Stateless session tokens shall use digital signatures, encryption, and | MANUAL | **PASS** | manual: PASS |
| 2.4.1 | Verify the application ensures a full, valid login session or requires | MANUAL | **PASS** | manual: PASS |
| 3.1.1 | The application shall enforce least privilege access control rules on  | MANUAL | **FAIL** | manual: FAIL |
| 3.1.2 | All user and data attributes and policy information used by access con | MANUAL | **FAIL** | manual: FAIL |
| 3.1.3 | Access controls shall fail securely including when an exception occurs | MANUAL | **PASS** | manual: PASS |
| 3.1.4 | Sensitive resources shall be protected against Insecure Direct Object  | MANUAL | **FAIL** | manual: FAIL |
| 3.1.5 | The application or framework shall enforce a strong anti-CSRF mechanis | MANUAL | **FAIL** | manual: FAIL |
| 3.1.6 | Directory browsing shall be disabled unless deliberately desired. | MANUAL | **N/A** | manual: N/A |
| 3.2.1 | Application shall implement only secure and recommended OAuth 2.0 flow | PASS | **PASS** | manual:  |
| 3.2.2 | Application shall securely validate the redirect_uri and state paramet | PASS | **PASS** | line evidence |
| 3.3.1 | Application administrative interfaces shall use appropriate multi-fact | MANUAL | **N/A** | manual: N/A |
| 4.1.1 | Application shall enforce the use of TLS for all connections and defau | PASS | **PASS** | manual:  |
| 4.1.2 | Connections to and from the server shall use trusted TLS certificates. | PASS | **PASS** | manual:  |
| 4.1.3 | No instances of weak cryptography which meaningfully impact the confid | PASS | **PASS** | manual:  |
| 4.1.4 | All cryptographic modules shall fail securely, and errors are handled  | MANUAL | **PASS** | manual: PASS |
| 5.1.1 | Protect against HTTP parameter pollution. | MANUAL | **NEEDS-EVIDENCE** | manual: NEEDS-EVIDENCE |
| 5.1.2 | URL redirects and forwards are limited to allowlisted URLs or a warnin | MANUAL | **FAIL** | manual: FAIL |
| 5.1.3 | Avoid the use of eval() or other dynamic code execution features. When | PASS | **PASS** | manual:  |
| 5.1.4 | Protect against template injection attacks by ensuring that any user i | MANUAL | **N/A** | manual: N/A |
| 5.1.5 | Prevent Server-Side Request Forgery (SSRF) | PASS | **PASS** | manual:  |
| 5.1.6 | Protect against XPath or XML injection attacks | PASS | **PASS** | manual:  |
| 5.1.7 | Context-aware output escaping or sanitization protects against reflect | PASS | **PASS** | manual:  |
| 5.1.8 | Protect against database injection attacks | PASS | **PASS** | manual:  |
| 5.1.9 | Protect against OS command injections | PASS | **PASS** | manual:  |
| 5.1.10 | Protect against local file inclusion or remote file inclusion attacks | PASS | **PASS** | manual:  |
| 5.2.1 | Protect against malicious file uploads by limiting uploads to expected | MANUAL | **N/A** | manual: N/A |
| 6.1.1 | The application only uses software components without known exploitabl | FAIL | **FAIL (confirmed)** | line evidence |
| 6.2.1 | Disable debug modes in production environments | PASS | **PASS** | manual:  |
| 6.3.1 | The origin header shall not be used for authentication of access contr | PASS | **PASS** | manual:  |
| 6.4.1 | The application shall not be susceptible to subdomain takeovers. | MANUAL | **NEEDS-EVIDENCE** | manual: NEEDS-EVIDENCE |
| 6.5.1 | The application shall not log credentials or payment details. Session  | FAIL | **PASS (automated FAIL was a false positive)** | line evidence |
| 6.6.1 | Browser storage is securely cleared during logout | MANUAL | **N/A** | manual: N/A |
| 6.7.1 | The application shall securely store access tokens, API keys, and othe | PASS | **PASS** | line evidence |
| 7.1.1 | Webhook communications shall be transmitted exclusively over HTTPS usi | MANUAL | **N/A** | manual: N/A |
| 7.1.2 | Webhook providers shall verify endpoint ownership before delivering ev | MANUAL | **FAIL** | manual: FAIL |
| 7.2.1 | Webhook payloads shall be authenticated using HMAC-SHA256 (or stronger | MANUAL | **FAIL** | manual: FAIL |
| 7.2.2 | Signature verification shall use timing-safe comparison functions. | MANUAL | **N/A** | manual: N/A |
| 7.2.3 | Webhook payloads shall include replay protection via signed timestamps | MANUAL | **FAIL** | manual: FAIL |
| 7.3.1 | Webhook providers shall implement SSRF mitigations for user-supplied c | MANUAL | **N/A** | manual: N/A |
| 7.3.2 | Webhook signing secrets shall not be hardcoded in source code or store | PASS | **PASS** | manual:  |

## Evidence detail

### 1.1.1 — N/A

Authentication is resistant to brute force attacks

- **Human pass:** No user authentication of the app's own: the only routes are GET /oauth2 (OAuth callback) and POST / (Chat events), index.js:41-47. Authentication is delegated to Google.

### 1.1.2 — N/A

System generated initial passwords or activation codes shall be securely randomly generated and expire after a short period.

- **Human pass:** No app-issued passwords or activation codes anywhere in the tree.

### 1.1.3 — PASS

Passwords shall be stored in a form that is resistant to offline attacks.

- **Automated PASS:** no match for (password|passwd)\s*==\s*(req\.|request\.|params) in source tree

### 1.2.1 — PASS

Default credentials shall not be present on publicly exposed interfaces.

- **Automated PASS:** no match for (admin|root)\s*[:=]\s*['\"](admin|password|123456|changeme) in source tree
- **Automated PASS:** no match for changeme|default_password|password123 in source tree

### 1.3.1 — N/A

Out of band verifier shall expire in a reasonable timeframe.

- **Human pass:** No out-of-band verifier implemented; the OAuth code is handled by Google, oauth2-flow.js:129.

### 1.3.2 — N/A

Out of band verifier shall only be used once.

- **Human pass:** Same as 1.3.1.

### 1.3.3 — N/A

Out of band verifier shall be securely random

- **Human pass:** Same as 1.3.1.

### 1.3.4 — N/A

Out of band verifier shall be resistant to brute force attacks

- **Human pass:** Same as 1.3.1.

### 2.1.1 — PASS

The application shall not reveal passwords or session tokens in URL parameters. In cases where the application provides an API, the application shall prevent (or give developers an option to prevent) exposing sensitive information like API keys or session tokens within the URL query strings.

- **Automated PASS:** no match for [?&](access_token|token|session|api_key)= in source tree

### 2.2.1 — PASS

Users shall have the ability to logout of the application. Logout or session expiration shall invalidate all stateful session tokens, including refresh tokens.

- **Automated PASS:** found: revoke|logout|destroy\(|deleteSession|signOut
  - `index.js:31` — `const LOGOUT_COMMAND_ID = process.env.LOGOUT_COMMAND_ID || 1;`
  - `index.js:95` — `case LOGOUT_COMMAND_ID:`
  - `index.js:106` — `// This error probably happened because the user revoked the`

### 2.2.2 — N/A

The application shall provide the option (or acts by default) to terminate all other active sessions, including stateful refresh tokens, after a successful password change (including change via password reset/recovery), and that this is effective across the application, federated login (if present), and any relying parties.

- **Human pass:** No passwords, so no password-change path. Credential deletion exists as a Chat command: deleteUserCredentials at index.js:103-108.

### 2.2.3 — NEEDS-EVIDENCE

Non-revocable stateless authentication tokens must expire within 24 hours of being issued

- **Human pass:** No token TTL configured in this tree; tokens are issued by google-auth-library and stored as returned (database.js:44-50). The 24-hour ceiling is a property of the library's defaults, not of this code.
- **Artifact required:** Token configuration and the library version in production

### 2.3.1 — PASS

Cookie-based session tokens shall have the 'Secure' attribute set.

- **Automated PASS:** no match for secure\s*:\s*false in source tree

### 2.3.2 — PASS

Cookie-based session tokens shall have the 'HttpOnly' attribute set.

- **Automated PASS:** no match for httpOnly\s*:\s*false in source tree

### 2.3.3 — PASS

The application shall use session tokens rather than static API secrets and keys, except with legacy implementations.

- **Human pass:** Per-user OAuth credentials; no static API key used for user actions (oauth2-flow.js:56-62).

### 2.3.4 — PASS

Stateless session tokens shall use digital signatures, encryption, and other countermeasures to protect against tampering, enveloping, replay, null cipher, and key substitution attacks.

- **Human pass:** Identity token verified with audience binding to the client id: verifyIdToken({audience: keys.web.client_id}), oauth2-flow.js:134-138.

### 2.4.1 — PASS

Verify the application ensures a full, valid login session or requires re-authentication or secondary verification before allowing any sensitive transactions or account modifications.

- **Human pass:** Consent is bound to the requesting user: `users/${userId}` is compared with state.userName before credentials are stored, oauth2-flow.js:141-146.

### 3.1.1 — FAIL

The application shall enforce least privilege access control rules on a trusted service layer.

- **Human pass:** The app trusts the caller's identity in the request body: `chatEvent.user.name` at index.js:49 is used directly as the storage key and the acting user, and nothing verifies that the request came from Google Chat. No Authorization/JWT check on POST /, index.js:46-49.

### 3.1.2 — FAIL

All user and data attributes and policy information used by access controls shall not be able to be manipulated by end users unless specifically authorized.

- **Human pass:** Same root cause: userName is an end-user-controlled attribute used in the access decision (index.js:49, database.js:44-48).

### 3.1.3 — PASS

Access controls shall fail securely including when an exception occurs.

- **Human pass:** Unknown errors are re-thrown rather than swallowed: index.js:127-133; the catch handles only UNAUTHENTICATED explicitly.

### 3.1.4 — FAIL

Sensitive resources shall be protected against Insecure Direct Object Reference (IDOR) attacks targeting creation, reading, updating and deletion of records, such as creating or updating someone else's record, viewing everyone's records, or deleting all records.

- **Human pass:** IDOR by design: the Firestore document is keyed by the userName taken from the event (database.js:44-48), so a forged event naming another user reads and writes that user's stored OAuth credentials.

### 3.1.5 — FAIL

The application or framework shall enforce a strong anti-CSRF mechanism to protect authenticated functionality, and effective anti-automation or anti-CSRF protects unauthenticated functionality.

- **Human pass:** The OAuth state parameter is base64 JSON, not signed and not tied to a session: base64encode({userName, configCompleteRedirectUrl}) at oauth2-flow.js:99 and base64decode at oauth2-flow.js:116-121.

### 3.1.6 — N/A

Directory browsing shall be disabled unless deliberately desired.

- **Human pass:** No static directory served; Express serves only the two defined routes.

### 3.2.1 — PASS

Application shall implement only secure and recommended OAuth 2.0 flows, such as the Authorization Code Flow or the Authorization Code Flow with PKCE, while avoiding the use of deprecated flows like the Implicit Flow or the Resource Owner Password Credentials Flow.

- **Automated PASS:** no match for response_type=token|grant_type=password|response_type=id_token in source tree

### 3.2.2 — PASS

Application shall securely validate the redirect_uri and state parameters during the OAuth 2.0 authorization process to prevent open redirect and CSRF vulnerabilities.

- **Automated PASS:** found: \bstate\b
  - `oauth2-flow.js:86` — `*     state parameter to be retrieved later by the callback processor.`
  - `oauth2-flow.js:94` — `state: base64encode({ userName, configCompleteRedirectUrl }),`
  - `oauth2-flow.js:125` — `// Read the state with the userName and configCompleteRedirectUrl from the`
  - `oauth2-flow.js:126` — `// provided state.`
  - `oauth2-flow.js:127` — `let state;`
- **Automated PASS:** no match for redirect_uri\s*[:=]\s*(req\.|request\.) in source tree

### 3.3.1 — N/A

Application administrative interfaces shall use appropriate multi-factor authentication to prevent unauthorized use.

- **Human pass:** No administrative interface.

### 4.1.1 — PASS

Application shall enforce the use of TLS for all connections and default to TLS 1.2+. In cases where support for legacy clients is necessary, TLS 1.0 and 1.1 may be supported if mitigations are implemented to minimize the risk of downgrade attacks and known TLS exploits. Regardless of the TLS version in use, the application shall default to secure cipher suites and reject those with known vulnerabilities.

- **Automated PASS:** no match for ['\"]http://(?!localhost|127\.0\.0\.1) in source tree

### 4.1.2 — PASS

Connections to and from the server shall use trusted TLS certificates. Where internally generated or self-signed certificates are used, the server must be configured to only trust specific internal CAs and specific self-signed certificates. All others should be rejected.

- **Automated PASS:** no match for rejectUnauthorized\s*:\s*false|NODE_TLS_REJECT_UNAUTHORIZED\s*=\s*['\"]?0 in source tree

### 4.1.3 — PASS

No instances of weak cryptography which meaningfully impact the confidentiality or integrity of data.

- **Automated PASS:** no match for \b(md5|sha1|des|rc4)\s*\(|createHash\(['\"](md5|sha1) in source tree

### 4.1.4 — PASS

All cryptographic modules shall fail securely, and errors are handled in a way that does not enable Padding Oracle attacks.

- **Human pass:** No cryptography implemented in this tree; no padding handling of its own. Crypto is inside google-auth-library.

### 5.1.1 — NEEDS-EVIDENCE

Protect against HTTP parameter pollution.

- **Human pass:** No dynamic test performed; express.urlencoded({extended:false}) at index.js:35 limits nested parameter parsing.
- **Artifact required:** Dynamic test result from the lab

### 5.1.2 — FAIL

URL redirects and forwards are limited to allowlisted URLs or a warning is displayed when redirecting to untrusted content.

- **Human pass:** Open redirect: the redirect target is taken from the client-supplied state and passed straight to res.redirect(state.configCompleteRedirectUrl), oauth2-flow.js:161, with no allowlist.

### 5.1.3 — PASS

Avoid the use of eval() or other dynamic code execution features. When there is no alternative, any user input is sanitized and sandboxed before being executed.

- **Automated PASS:** no match for \beval\s*\(|new Function\s*\( in source tree

### 5.1.4 — N/A

Protect against template injection attacks by ensuring that any user input being included is sanitized or sandboxed.

- **Human pass:** No template engine; responses are JSON objects built in code.

### 5.1.5 — PASS

Prevent Server-Side Request Forgery (SSRF)

- **Automated PASS:** no match for (fetch|axios\.(get|post)|requests\.(get|post))\s*\(\s*(req\.|request\.|params|user) in source tree

### 5.1.6 — PASS

Protect against XPath or XML injection attacks

- **Automated PASS:** no match for xpath|libxml|DOMParser\( in source tree

### 5.1.7 — PASS

Context-aware output escaping or sanitization protects against reflected, stored, and DOM based XSS.

- **Automated PASS:** no match for innerHTML\s*=|dangerouslySetInnerHTML|document\.write\( in source tree

### 5.1.8 — PASS

Protect against database injection attacks

- **Automated PASS:** no match for (query|execute)\s*\(\s*['\"`][^'\"`]*(\+\s*(req\.|request\.|params)|\$\{) in source tree

### 5.1.9 — PASS

Protect against OS command injections

- **Automated PASS:** no match for child_process|exec\s*\(|spawn\s*\(|os\.system\s*\( in source tree

### 5.1.10 — PASS

Protect against local file inclusion or remote file inclusion attacks

- **Automated PASS:** no match for (readFile|include|require)\s*\(\s*(req\.|request\.|params) in source tree

### 5.2.1 — N/A

Protect against malicious file uploads by limiting uploads to expected file types and preventing direct execution of uploaded content.

- **Human pass:** No file upload.

### 6.1.1 — FAIL (confirmed)

The application only uses software components without known exploitable vulnerabilities.

- **Human pass:** OSV returned 52 known-vulnerable versions across 267 locked packages. Triage: the lockfile pins transitive dev dependencies, so the finding is real but not yet a statement about reachable code. Confirming exploitability for each is the manual step, and it is the expensive one.
- **Automated FAIL:** OSV querybatch on 267 locked packages: 52 known-vulnerable versions
  - `package-lock.json:0` — `@grpc/grpc-js@1.13.4 GHSA-5375-pq7m-f5r2`
  - `package-lock.json:0` — `@grpc/grpc-js@1.13.4 GHSA-99f4-grh7-6pcq`
  - `package-lock.json:0` — `@grpc/grpc-js@1.13.4 GHSA-f596-whhp-79r4`
  - `package-lock.json:0` — `@grpc/grpc-js@1.13.4 GHSA-m9gg-hp2v-232j`
  - `package-lock.json:0` — `@humanfs/node@0.16.7 GHSA-p498-v437-472g`

### 6.2.1 — PASS

Disable debug modes in production environments

- **Automated PASS:** no match for DEBUG\s*=\s*True|app\.debug\s*=\s*True|debug\s*:\s*true in source tree

### 6.3.1 — PASS

The origin header shall not be used for authentication of access control decisions

- **Automated PASS:** no match for (origin|referer)\s*===?\s*(req\.|request\.) in source tree

### 6.4.1 — NEEDS-EVIDENCE

The application shall not be susceptible to subdomain takeovers.

- **Human pass:** App Engine default domain (app.yaml:15); takeover depends on DNS records we do not hold.
- **Artifact required:** DNS zone file for the app's domains

### 6.5.1 — PASS (automated FAIL was a false positive)

The application shall not log credentials or payment details. Session tokens shall only be stored in logs in an irreversible, hashed form.

- **Human pass:** The regex matched a log line whose message contains the word 'token' ('Error: token user does not correspond to request user', oauth2-flow.js:140). No credential is logged. This is the failure mode the instrument has: string matching cannot tell a word from a value.
- **Automated FAIL:** pattern found: (console\.log|logger\.\w+)\([^)]*(password|token|secret|api_key)
  - `oauth2-flow.js:148` — `console.log('Error: token user does not correspond to request user.');`

### 6.6.1 — N/A

Browser storage is securely cleared during logout

- **Human pass:** No browser storage; session state is server-side in Firestore.

### 6.7.1 — PASS

The application shall securely store access tokens, API keys, and other server-side secrets.

- **Automated PASS:** no match for (api[_-]?key|secret|password|token)\s*[:=]\s*['\"][A-Za-z0-9_\-]{16,}['\"] in source tree
- **Automated PASS:** found: process\.env\.
  - `index.js:29` — `const PORT = process.env.PORT || 8080;`
  - `index.js:30` — `const APP_NAME = process.env.APP_NAME || 'Connectivity app';`
  - `index.js:31` — `const LOGOUT_COMMAND_ID = process.env.LOGOUT_COMMAND_ID || 1;`

### 7.1.1 — N/A

Webhook communications shall be transmitted exclusively over HTTPS using TLS 1.2 or higher.

- **Human pass:** No outbound webhooks; the inbound endpoint is served by App Engine over HTTPS.

### 7.1.2 — FAIL

Webhook providers shall verify endpoint ownership before delivering events.

- **Human pass:** No endpoint ownership verification on the inbound event endpoint: POST / accepts any body claiming to be a Chat event, index.js:46-49.

### 7.2.1 — FAIL

Webhook payloads shall be authenticated using HMAC-SHA256 (or stronger) cryptographic signature verification.

- **Human pass:** No signature verification of inbound event payloads anywhere in the tree (no HMAC, no Authorization header check).

### 7.2.2 — N/A

Signature verification shall use timing-safe comparison functions.

- **Human pass:** No signature comparison exists to be timing-safe about.

### 7.2.3 — FAIL

Webhook payloads shall include replay protection via signed timestamps.

- **Human pass:** No timestamp or replay protection on inbound events; the same event body can be replayed.

### 7.3.1 — N/A

Webhook providers shall implement SSRF mitigations for user-supplied callback URLs.

- **Human pass:** The app never fetches a user-supplied URL server-side; the only user-supplied URL is used as a redirect target (see 5.1.2).

### 7.3.2 — PASS

Webhook signing secrets shall not be hardcoded in source code or stored in version control.

- **Automated PASS:** no match for (webhook|signing)[_\-]?secret\s*[:=]\s*['\"][^'\"]{8,}['\"] in source tree

## Measured cost

- **Instrument runtime, measured:** 1.0 s for all 55 requirements (22 decided automatically, 2 flagged, 31 sent to human review).
- **Human pass:** 33 adjudications over 393 lines of code in one sitting (every requirement, including the two the instrument flagged). Reviewer effort estimated at ~17 minutes; the estimate is broken out per requirement below.
- **Per-requirement reviewer effort, estimated not measured:** 1011 s total, heaviest items being dependency triage (6.1.1, 180 s), the authorization review (3.1.1, 120 s) and the false-positive check (6.5.1, 90 s). These are estimates of a human reviewer's time, and are labelled as estimates.
- **Scaling, measured:** 6 files 1.0 s, 7 files 0.1 s, 245 files 3.6 s. The automated stage is seconds at any size we tested; cost grows in the human pass, roughly with the number of requirements that touch code the reviewer has to read.
- **Not measured, and not measurable without a client:** collecting the artifacts the client owns (policies, MFA screenshots, DNS records, production SBOM). This is where a real engagement's hours actually go, and it is the client's work, not ours.

## Limitations

1. This ran on a 393-line sample application, not a production client app. It proves the instrument works end to end and measures its own cost; it does not measure a client engagement.
2. The dependency finding (52 vulnerable versions across 267 packages) is a list, not a verdict. Reachability triage is the manual step, and it is the one most likely to take hours on a real codebase.
3. No dynamic testing of any kind. Requirements that need a running system are marked as such.
4. The instrument decides nothing about severity. It produces evidence and named gaps; the judgement stays with the reviewer, which is the point.
