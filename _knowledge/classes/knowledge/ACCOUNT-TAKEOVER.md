# Account takeover: the composed flow, the step that carries it, and the refuter for each

Read this before the first request on any host with a login, a reset form or a second factor. Account takeover is not one
bug. It is a chain of ordinary steps where one step trusts something the caller controls, and the class pays only when the
chain ends in a session the attacker did not have. This file holds seven composed flows, the request or documented
behaviour each one turns on, and the refuter that closes it.

**Ids here are local to this file** (`ATO-1` onwards) and do not consume the class-axis `C` space.

**CONFIRMED BY: none.** Nothing in this file has been run on a target of ours. Every row's `Tested against` and `Result`
cells are `-` because no lane has measured any of them. This class was written from public sources on 2026-12-10 and it is
not measured knowledge. A reader who takes it for a measured class has been misled, and that is the failure this paragraph
exists to prevent.

**What the Provenance letters mean here**, since two codes are in use in this directory: `F` means the capture prints a
request line or a full URL a lane could send; `P` means the capture names the behaviour and prints no request, so the
request has to be built from the target's own flow. Both are public sources. Neither is a measurement.

## 1. The falsifier: what closes an account takeover

Four steps, cheapest first. A lane runs them in this order and the first one that fails ends the flow.

1. **Record the legitimate run first.** The reset mail for the lane's own address, the 2FA code for the lane's own
   account, the OAuth round trip for the lane's own client. Timestamped, with the token or code as it arrived. Without
   this record there is nothing to compare a tampered run against, and the claim becomes "I got a 200".
2. **Change one variable, the one the step trusts.** The `Host` header on the reset request, the code value on the verify
   step, the `redirect_uri` on the authorization request, the email field on the profile patch. One variable, because a
   second change makes the answer unattributable.
3. **Hold the victim's seat.** A second account, or the lane's own account in a second browser, taking the attacker's part
   of the flow. The takeover is proven when that seat ends up with a session for the first account, not when a mail
   arrives somewhere unexpected.
4. **Check the session, not the response.** A reset mail delivered to the attacker's host, a code accepted, a token
   returned: each is a step. The class is closed when the attacker's seat holds a valid session for the victim, and it is
   `unmeasured` when the response says success and no session follows.

**What closes it:** the tampered run answered exactly as the legitimate run did, with the token or code bound to the
account that requested it. **What opens it:** the attacker's seat holding a session for the other account, with the
legitimate run as the control. **What neither does:** a 200 on the verify step with no session issued is a step, not the
class, and it belongs in the writeup as the step it is.

The refuter for each entry, in one line each:

| Entry | The refuter that closes it |
| --- | --- |
| ATO-1 | The mail arrives with the link built from the configured public host, not the request's `Host` |
| ATO-2 | The reset response carries no token field, and the token in the mail is single use and expires |
| ATO-3 | The profile patch ignores the query string, or a reset to the new address requires confirming the old one |
| ATO-4 | The verify step reads only own properties, or the code is bound to the account and the issued session |
| ATO-5 | `redirect_uri` matches exactly against a registered value, and `state` is compared to the session |
| ATO-6 | The pre-change token answers 401 after the password changes |
| ATO-7 | The second request invalidates the first token, and a used token answers as expired |

## 2. The requests that worked

| ID | Primitive | Class | Precondition it needs | Shape, where the source gives one | Provenance | Source | Tested against | Result |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ATO-1 | The reset mail is built from the request's host, so the link in the victim's inbox points at a host the caller chose | authn / password reset | A reset endpoint that builds its link from `Host` or `X-Forwarded-Host`, and a mailbox the lane can read for its own address | [A: X123 "POST https://example.com/reset.php HTTP/1.1" captures/x123-payloadsallthethings-account-takeover.md] with [A: X123 "Host: [ATTACKER.DOMAIN.TLD]" captures/x123-payloadsallthethings-account-takeover.md], and the link shape it produces: [A: X123 "https://[ATTACKER.DOMAIN.TLD]/reset-password.php?token=TOKEN" captures/x123-payloadsallthethings-account-takeover.md] | F | X123 O 2026-12-10 | - | - |
| ATO-2 | The reset endpoint answers with the token, so the mailbox is not the only place the token goes, and the token can be replayed or outlive its window | authn / password reset | A reset response that carries a token field, plus a second request to the same address to test invalidation | [A: X123 "Inspect the server response and check for `resetToken`" captures/x123-payloadsallthethings-account-takeover.md] and the URL the token is spent on: [A: X123 "https://example.com/v3/user/password/reset?resetToken=[THE_RESET_TOKEN]&email=[THE_MAIL]" captures/x123-payloadsallthethings-account-takeover.md]. Reuse and expiry are the source's own two list items: [A: X123 "Token reuse" captures/x123-payloadsallthethings-account-takeover.md] and [A: X123 "Token expiration date" captures/x123-payloadsallthethings-account-takeover.md] | F | X123 O 2026-12-10 | - | - |
| ATO-3 | The profile patch takes its body from the query string, so an address the attacker controls becomes the account's recovery address and the reset does the rest | authn / account recovery | A profile update route whose body can be supplied from the query string, and a reset flow that trusts the stored address without re-verifying it | [A: X20 "/api/v2/user?email=attacker@example.com&a=a/invites/../" captures/x20-cspt-prototype-2fa.md] and the request that carried it: [A: X20 "Successful PoC PUT /api/v2/user?email=attacker@wearehackerone.com returns 200 OK." captures/x20-cspt-prototype-2fa.md] and the result: [A: X20 "The query string was accepted as a profile patch request body." captures/x20-cspt-prototype-2fa.md]. The published chain was rewrite the email, reset the password, sign in | F | X20 O 2026-04-16 | - | - |
| ATO-4 | The second-factor step looks the code up in an object without an own-property check, so a key that resolves on the prototype passes and a session is issued | authn / second factor | A verify route that indexes a lookup object with the caller's value, and a login already past the password step | [A: X20 "POST /api/v2/auth/login HTTP/1.1" captures/x20-cspt-prototype-2fa.md] carrying [A: X20 "X-2FA-Code: __proto__" captures/x20-cspt-prototype-2fa.md], and the mechanism: [A: X20 "`if (pendingCodes[code])` does not use `Object.hasOwn()`" captures/x20-cspt-prototype-2fa.md] | F | X20 O 2026-04-16 | - | - |
| ATO-5 | The authorization response is delivered to a URI the caller chose, or accepted without `state`, so the victim's code lands in the attacker's session | authn / OAuth and OIDC | A client whose `redirect_uri` match is a domain or a prefix rather than an exact value, or a `state` the client does not compare | [A: X124 "https://www.example.com/signin/authorize?[...]&redirect_uri=https://localhost.evil.com" captures/x124-payloadsallthethings-oauth-misconfiguration.md] and the binding the client is supposed to do: [A: X124 "The client SHOULD utilize the \"state\" request parameter to deliver this value to the authorization server when making an authorization request." captures/x124-payloadsallthethings-oauth-misconfiguration.md] | F | X124 O 2026-12-10 | - | - |
| ATO-6 | The password changes and the existing sessions are not revoked, so the attacker's copy of the token stays valid | authn / session | A product that documents session lifetime, and a pre-change token held by the lane in a second browser | No request line is printed by the source, which documents the behaviour: [A: S66 "The authentication token needs to be included in every request sent to the API gateway while the user is logged-in." captures/meddbase-auth-methods.md] and [A: S66 "It changes on login/logout" captures/meddbase-auth-methods.md]. The lane's request is the product's own reset flow, then the pre-change token replayed against any authenticated route | P | S66 V living doc, fetched 2026-12-07 | - | - |
| ATO-7 | The reset link is accepted more than once, or after the window the product claims, so a token seen once stays a credential | authn / password reset | Two reset requests to the same address, and the first token used after the second is issued and again after it has been spent | No request is printed. The behaviour is two items in the source's own list of what to test: [A: X123 "Token reuse" captures/x123-payloadsallthethings-account-takeover.md] and [A: X123 "Token expiration date" captures/x123-payloadsallthethings-account-takeover.md]. The lane's requests are the product's own reset endpoints, twice, with the token from the first mail | P | X123 O 2026-12-10 | - | - |

## 3. What separated the paid report from the unpaid ones

Two separations, both visible in the sources rather than argued.

**The chain ends in a session, or it ends in a step.** The $15k case in `X20` was paid for the chain, and the writeup
shows the end of it: the verify step answering with a session token when no valid code was ever sent. A reset endpoint
that returns a token field, on its own, is an information disclosure with a severity that depends on what the token
buys. The separation is whether the attacker's seat holds a session for the other account, which is the same test as
section 1 step 4, and it is why the falsifier and the payout condition are the same sentence.

**The credential the attacker needed at the start.** Every programme that pays for this class excludes the version where
the starting credential was already stolen: possession of a working password, or an ATO inherited from a credential dump,
is not a vulnerability in the product. The classes that pay are the ones where the attacker starts with nothing but a
victim identifier. `ATO-1` to `ATO-5` all start from nothing; a lane that writes up "I logged in with a leaked password"
has written a note, and the taxonomy file records the programme language for that in its account-takeover row.

**Which layer owned the mistake.** If the reset link was wrong because a shared cache stored another user's response,
the row is `CACHE-DESYNC.md` and its falsifier, not this one. If the token was readable because the page rendered it into
the DOM, the row is `XSS.md`. This file holds the flows where the application itself minted or checked the credential.

## 4. Reach on a stack we have already mapped (rule 71)

Four rows, and every one of them is a register row rather than a stack row. The register already holds this class on the
hybris estate and on meddbase and no class file has ever named any of it, so the citation below is the register's own row
and the stack row numbers stay unwritten until a lane measures one.

| Register row | What the register already holds | The first request on a mapped target | What the answer tells you | Tested against |
| --- | --- | --- | --- | --- |
| `S24` | SAP Commerce: [A: S24 "a user can misuse the forgotten password functionality to gain access to a Composable Storefront B2B site for which early login and registration is activated, without requiring the merchant to approve the account beforehand" captures/cve-2024-39597-cveorg.md] - CVSS 7.2, note 3490515, HY_COM 2205 and COM_CLOUD 2211 | On a mapped B2B site with early login, run the forgotten-password flow for an address with no merchant-approved account, then take the state the flow returns to the B2B site | A session or a registration step the merchant never approved is this class open on the stack. A refusal that names the approval closes it | - |
| `S25` | SAP Commerce: [A: S25 "a locked B2B user can misuse the forgotten password functionality to un-block his user account again and re-gain access" captures/cve-2023-42481.md] - CVSS 8.1, CWE-640, note 3394567 | Lock an account with failed sign-ins, run the forgotten-password flow on it, then sign in with the new password | A locked account that signs in after a reset is the class. A locked account still refusing after the reset closes it, and the difference is the account-state change, not the reset | - |
| `S26` | SAP Commerce login page: [A: S26 "They can inject code that allows them to redirect submissions from the affected login form to their own server." captures/cve-2022-41204.md] and [A: S26 "This allows them to steal credentials and hijack accounts." captures/cve-2022-41204.md] - CWE-601, note 3239152, scored 9.6 on release | The login page with a manipulated URL parameter, and where the form's action points afterwards | A form action pointing at a host the caller chose is the class. An action that stays on the origin closes it. Same estate, same class, different step from `ATO-1`: the mail is not the carrier here, the page is | - |
| `S66` | meddbase API documentation: [A: S66 "The authentication token needs to be included in every request sent to the API gateway while the user is logged-in." captures/meddbase-auth-methods.md] with its session-lifetime and logout rows | Log in, complete 2FA, change the password, then replay the pre-change token against an authenticated route | A pre-change token that still answers 200 is `ATO-6` open on the stack. A 401 closes it and is worth writing down | - |

The four rows name the register's own row and not a stack row number. A row number invented here would look like
coverage and would put a class claim behind a stack claim nobody measured; the register's row is the citation until a lane
measures one and writes the number in.

## 5. What this file does not hold

- **Nothing measured.** `CONFIRMED BY: none` for all seven rows, and no lane has run any of them. The first lane to run
  one lands the `Tested against` cell and the verdict in the same commit, per rule 61's loop back.
- **Four flows from the brief are not entries here.** Reset-token prediction from the token's own structure is only half
  held: `ATO-2` tests where the token appears, not whether the algorithm is guessable, and the source's list of algorithm
  inputs (`Timestamp`, `UserID`, `Email of User`, `Small token sequence`, `Token reuse`) is a checklist rather than a request.
  Email-parameter pollution and the `cc:`/`bcc:` variants belong to the same source and would make an eighth entry.
  Username collision and unicode normalization belong with registration, not recovery. XSS to cookie belongs to `XSS.md`
  and citing it here would give a lane two falsifiers in one file.
- **No capture was written for `S66`, `X20` or `X124` by this file.** `S66` and `X20` already had captures in the
  register; `X124` is delivered with this file as `captures/x124-payloadsallthethings-oauth-misconfiguration.md`, and `X123`
  as `captures/x123-payloadsallthethings-account-takeover.md`. Both carry a requested key rather than an allocated one,
  because keys are allocated by the lifecycle lane, not by the lane that needs them.
- **`C4`'s other half is the agent family's.** The row is claimed here because its outcome is a taken-over login, which is
  what this file is about, and a class file is defined by the outcome rather than by which subsystem the flaw sits in. The
  row's attacker surface is a malicious MCP server, and that half of the shape is taught by the agent family and not here.
  A lane reading `C4` should know the file holds the login half and not the server half.
- **Section 6 is generated, and generating it needed one edit to the script.** The block below was written by
  `scripts/knowledge-class-axis.py --write` against a checkout carrying the real `PRIMITIVES.md`, the real lint and the
  captures this file anchors. The script holds its claim decisions in one dict, so a new class file has to be named there
  before it can carry a block: this file claims `C4`, `C5`, `C6`, `C7` and `C36`, which the script listed as unclaimed
  with the reason "the authn family has no class file". That edit travels in the patch request beside this file, because
  the script is the class axis lane's file and not this one's. `C35` stays with `IDOR-ADMIN.md`, which already claims it
  and states its mechanism, and `C55` stays unclaimed because it is CSRF rather than recovery.
<!-- knowledge-class-axis:begin - generated by scripts/knowledge-class-axis.py from _knowledge/classes/PRIMITIVES.md; do not edit -->
## 6. The class-axis rows for this family

The axis holds 5 rows for this class. Generated from `_knowledge/classes/PRIMITIVES.md` so a lane
does not have to know the axis to find them; the sections above teach how to work them, and each
row's own `Tested against` cell says what has been measured on it.

- `C4` - authn / agent-to-IdP trust - A malicious MCP server takes over the client's OAuth login
- `C5` - authn / identity - Device-code sign-in where the session and the client are both transferable
- `C6` - authn / SSO - The SAML signature verifies on one node and the application reads another
- `C7` - authn / SSO - `RelayState` as an open redirect on the identity provider's own domain
- `C36` - authn / SSO - OAuth `state` compared against a cookie the attacker can set

<!-- knowledge-class-axis:end -->
