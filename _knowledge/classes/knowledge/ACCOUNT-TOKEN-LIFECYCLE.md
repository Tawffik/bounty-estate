# Account token lifecycle: the token is the credential, and nothing behind it can be revoked

Read this before the first authenticated request on a host that hands the browser a token. A JWT is a header, a payload
and a signature, and every entry below is a way one of those three is trusted more than it should be: the signature is not
checked, the header chooses the algorithm, the header names the key, or the token is self-contained and nothing can take
it back. The class pays when the forged or surviving token reaches an authorization decision, not when it merely
authenticates.

**Ids here are local to this file** (`TOK-1` onwards) and do not consume the class-axis `C` space.

**CONFIRMED BY: none.** Nothing in this file has been run on a target of ours. Every row's `Tested against` and `Result`
cells are `-` because no lane has measured any of them. This class was written from a public source on 2026-12-10 and it
is not measured knowledge. A reader who takes it for a measured class has been misled, and that is the failure this
paragraph exists to prevent.

**What the Provenance letters mean here**: `F` means the capture prints a token, a payload or a command a lane could send;
`P` means the capture names the behaviour and prints nothing to send, so the request has to be built from the target's own
flow. Both are public sources. Neither is a measurement.

**Why every row here is `P` and not `F`.** Neither source in hand prints an HTTP request for this class. `X125` prints a
token, the claims it decodes to, header blocks and a `hashcat` command; a second page was fetched while writing this file
(the PayloadsAllTheThings JSON Web Token page) and it prints `jwt_tool` commands with their arguments and no request
either, so it was not registered. A token in an `Authorization` header is a payload a lane can send, and the estate has
already written down what that is worth: `_shared/patches/2026-12-08-c35-payload-correction.md` records that a header value
is neither a method with a path nor a payload the lint recognises, and that the grade stays where it is until the lint's
payload test changes. So every row here is `P`, and the lane builds the request from the target's own authenticated flow.

**One capture, two stated defects.** `X125` is the PortSwigger JWT topic page read as markdown. The fetch lost the
arguments of its `hashcat` command and cut the algorithm-confusion section off after its first paragraph. Both are said
here and in the capture's own head rather than filled in from another page, and the entries that would have rested on them
are the ones this file does not hold.

## 1. The falsifier: what closes a token finding

| Entry | What closes it |
| --- | --- |
| `TOK-1` | The same token with one claim changed answers 401, or the claim comes back as it was sent |
| `TOK-2` | `alg` set to `none` with the trailing dot answers 401, and so do the capitalised and re-encoded variants |
| `TOK-3` | The wordlist run returns no secret, and a token re-signed with the candidate secret is refused |
| `TOK-4` | A token carrying our own embedded key answers 401 |
| `TOK-5` | A token whose `jku` points at our host answers 401, or the server never fetches it |
| `TOK-6` | A `kid` that traverses answers 401, while a control `kid` naming a real key still works |
| `TOK-7` | The pre-change token answers 401 after the password change. A 200 is the class |

## 2. The requests that worked

| ID | Primitive | Class | Precondition it needs | Shape, where the source gives one | Provenance | Source | Tested against | Result |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TOK-1 | The handler decodes the token and never verifies it, so the payload is the caller's to write | authn / token verification | A token accepted from the client, and one claim in it that changes what the caller may do | Change one claim, re-encode header and payload, keep the original signature, and send the token the page prints as the example [A: X125 "eyJraWQiOiI5MTM2ZGRiMy1jYjBhLTRhMTktYTA3ZS1lYWRmNWE0NGM4YjUiLCJhbGciOiJSUzI1NiJ9" captures/x125-portswigger-jwt.md]. The two methods the mistake sits between are named by the source [A: X125 "JWT libraries typically provide one method for verifying tokens and another that just decodes them." captures/x125-portswigger-jwt.md] and the mistake itself [A: X125 "Occasionally, developers confuse these two methods and only pass incoming tokens to the `decode()` method." captures/x125-portswigger-jwt.md] | P | X125 O 2026-12-10 | - | - |
| TOK-2 | The header's own `alg` decides how the server verifies, so a token that says it is unsigned is trusted unsigned | authn / token verification | A verifier that reads `alg` from the header and rejects only the exact string `none` | Set `alg` to `none`, empty the signature and keep the trailing dot: [A: X125 "unsecured JWT" captures/x125-portswigger-jwt.md] and [A: X125 "Even if the token is unsigned, the payload part must still be terminated with a trailing dot." captures/x125-portswigger-jwt.md]. The bypass the source names for a verifier that filters the string [A: X125 "such as mixed capitalization and unexpected encodings" captures/x125-portswigger-jwt.md] | P | X125 O 2026-12-10 | - | - |
| TOK-3 | The signing secret is a guessable string, so the attacker mints their own tokens and signs them | authn / token signing | HS256 or another symmetric algorithm, and one valid token from the target | The command the source prints, run offline against the token and a wordlist: [A: X125 "hashcat -a 0 -m 16500" captures/x125-portswigger-jwt.md] with its precondition [A: X125 "You just need a valid, signed JWT from the target server and a wordlist of well-known secrets." captures/x125-portswigger-jwt.md]. The capture lost the command's arguments in the fetch, so the wordlist flag has to come from the tool's own help and not from this row | P | X125 O 2026-12-10 | - | - |
| TOK-4 | The token carries the key that verifies it, so the attacker signs with their own key and ships it | authn / token verification | A verifier that accepts a `jwk` in the header instead of a fixed set | Embed our public key in the header, sign with the matching private key, and set `kid` to the embedded key's: the key id the source prints [A: X125 "ed2Nf8sb-sD6ng0-scs5390g-fFD8sfxG" captures/x125-portswigger-jwt.md] and the rule it breaks [A: X125 "Ideally, servers should only use a limited whitelist of public keys to verify JWT signatures." captures/x125-portswigger-jwt.md] | P | X125 O 2026-12-10 | - | - |
| TOK-5 | The token names the URL the verification key is fetched from, so the key comes from the attacker | authn / token verification | A verifier that fetches a JWK Set from the header's `jku` and does not pin the host | Point `jku` at our own JWK Set: the key id the source prints in its example set [A: X125 "75d0ef47-af89-47a9-9061-7c02a610d5ab" captures/x125-portswigger-jwt.md], the standard endpoint shape [A: X125 "/.well-known/jwks.json" captures/x125-portswigger-jwt.md], and the filter that has to be bypassed [A: X125 "More secure websites will only fetch keys from trusted domains, but you can sometimes take advantage of URL parsing discrepancies to bypass this kind of filtering." captures/x125-portswigger-jwt.md] | P | X125 O 2026-12-10 | - | - |
| TOK-6 | The key id is a path or a database key, so the file that becomes the verification key is one the attacker chose | authn / token verification | A `kid` used as a filename or a query value with no validation, and a symmetric algorithm | A `kid` that traverses to a predictable file, and the token signed with that file's contents as the secret: [A: X125 "../../path/to/file" captures/x125-portswigger-jwt.md] and the end of it [A: X125 "signing the token with a empty string will result in a valid signature." captures/x125-portswigger-jwt.md]. The database variant is named in the same section and is not printed | P | X125 O 2026-12-10 | - | - |
| TOK-7 | Nothing behind the token can revoke it, so the credential outlives the password change that was meant to kill it | authn / session | A self-contained token with no server-side record, and a password change or a logout the product offers | The lane's request is the product's own password change, then the pre-change token replayed against any authenticated route. No request is printed; the reason is the design the source states: [A: X125 "Instead, each token is an entirely self-contained entity." captures/x125-portswigger-jwt.md] and [A: X125 "This has several advantages, but also introduces a fundamental problem" captures/x125-portswigger-jwt.md] | P | X125 O 2026-12-10 | - | - |

## 3. What separated the paid report from the unpaid ones

**Where the token lands.** A forgeable token is graded low on its own: the VRT's nearest row for JWT is a P5, and the
shortlist ranks the class eleventh of twenty-five for that reason. What pays is the authorization decision behind it. A
token whose claim change reaches an admin surface, another tenant or another user's data is the report; a token that only
authenticates the account it already belongs to is a note. Every entry above is written so that the claim change is the
payload and the response that proves it is an authorization answer, not a login.

**Whether the token was already valid.** A forged token and an expired token that is still accepted are different bugs with
different owners. The first is a verification failure and the second is a lifecycle failure, and the second is the one a
product cannot fix by changing a library, which is why `TOK-7` is in this file and not folded into the others.

**What the attacker needed first.** A leaked secret, a leaked token or a wordlist hit are three different starting
positions. `TOK-3` starts from one valid token, which any account can get; `TOK-1`, `TOK-4`, `TOK-5` and `TOK-6` start from
a token the attacker signs themselves; `TOK-7` starts from a token the attacker already had legitimately. A report that
does not say which of the three it is has not said what the bug costs.

## 4. Reach on a stack we have already mapped (rule 71)

Three register rows already describe this class on stacks we have mapped, and no class file has named any of them.

| Register row | What the register already holds | The first request on a mapped target | What the answer tells you | Tested against |
| --- | --- | --- | --- | --- |
| `S31` | The Composable Storefront keeps the auth state in browser storage: [A: S31 "Auth state synced to browser storage." captures/spartacus-syncedauthstate.md] and derives the login state from a storage read rather than from the server [A: S31 "return Boolean(this.readStateFromStorage()?.token?.access_token);" captures/spartacus-syncedauthstate.md]. It deliberately drops one field on the way in [A: S31 "delete token.refresh_token;" captures/spartacus-syncedauthstate.md] | Read the storage entry the storefront writes, then replay its `access_token` from a second browser against an authenticated route after signing out of the first | A token that still answers after the sign-out is `TOK-7` open on the storefront. A 401 closes it, and the same read tells a lane whether the token is in `localStorage` or a cookie | - |
| `S23` | SAP Commerce sets its authentication cookies with the attribute off by default: [A: S23 "sets certain cookies with the SameSite attribute configured to None" captures/cve-2025-24875.md], Backoffice included | Take the session cookie from a signed-in browser and replay it from a second host with no cookie of its own | The cookie arriving is the precondition for every CSRF and fixation row; on its own it is not this class, and the row is here because it is the register's own statement about where the token lives | - |
| `S66` | meddbase documents the token as required on every call [A: S66 "The authentication token needs to be included in every request sent to the API gateway while the user is logged-in." captures/meddbase-auth-methods.md] and documents the session as kept alive by a validate call | Log in, complete the second factor, change the password, then replay the pre-change token against an authenticated route | A pre-change token still answering 200 is `TOK-7` on the stack. A 401 closes it and is worth writing down | - |

`S41` says the same thing about the Composable Storefront's access token and carries no capture in the register copy read
here, so it is named and not quoted. The three rows name register rows and not stack row numbers: a stack row is a
measurement, and there is none.

## 5. What this file does not hold

- **Nothing measured.** `CONFIRMED BY: none` for all seven rows, and no lane has run any of them.
- **No source found that prints a request for this class.** Two pages were opened and both print artefacts rather than
  traffic: `X125` a token and header blocks, the PayloadsAllTheThings JWT page `jwt_tool` commands. That is why every row is
  `P`. A page that prints `GET /api/me` with a forged `Authorization` header would make these rows `F` and has not been
  found yet.
- **Algorithm confusion has no entry.** The source names it and the capture's copy of the worked mechanism is missing, so
  an entry would be written from memory of the page rather than from the page. When a capture of that section exists, it
  becomes an eighth row.
- **`x5c` and `cty` are named by the source and not held here.** The `x5c` variant is the `jwk` injection through a
  certificate chain and belongs beside `TOK-4`; `cty` is a way into XXE and deserialization once verification is already
  broken, which belongs to those files.
- **Refresh-token rotation is not held.** No source in hand prints a rotation or reuse-detection flow, and `TOK-7` covers
  the access token that survives a change without claiming anything about the refresh grant.
- **The OAuth grant itself is not here.** `ACCOUNT-TAKEOVER.md` holds the authorization-request side (`ATO-5`) and claims
  the axis rows `C5` and `C36`; this file starts where a token exists.

<!-- knowledge-class-axis:begin - generated by scripts/knowledge-class-axis.py from _knowledge/classes/PRIMITIVES.md; do not edit -->
## 6. The class-axis rows for this family

The class axis holds no row for this class yet. Its rows are the file's own, above, and the
missing row is a gap in the axis rather than a pointer this file forgot: it is listed in
`scripts/knowledge-class-axis.py` as unclaimed, so the number of rows nothing reaches is visible.

<!-- knowledge-class-axis:end -->
