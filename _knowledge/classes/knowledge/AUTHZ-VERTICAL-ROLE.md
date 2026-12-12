# Vertical role escalation: the admin function, the value that decides who reaches it, and the rule that misses

Read this before the first request that reaches a function the account's own menu does not show. Vertical escalation is not
one bug: it is five different places an access decision can be made and four of them are in the request. The URL, a
parameter, a header that overrides the URL, the method, the path's spelling, the `Referer`, or the step in a flow. The class
pays when the low-privilege session reaches an action that changes data or issues privilege, not when a page merely renders.

**Ids here are local to this file** (`VROLE-1` onwards) and do not consume the class-axis `C` space.

**CONFIRMED BY: none.** Nothing in this file has been run on a target of ours. Every row's `Tested against` and `Result`
cells are `-` because no lane has measured any of them. This class was written from a public source on 2026-12-10 and it is
not measured knowledge. A reader who takes it for a measured class has been misled, and that is the failure this paragraph
exists to prevent.

**What the Provenance letters mean here**: `F` means the capture prints a URL, a request line or a parameter a lane could
send; `P` means the capture names the behaviour and prints nothing to send, so the request has to be built from the
target's own routes. Both are public sources. Neither is a measurement. Two of the seven rows are `F` and five are `P`,
because the source prints exactly one request block and the rest of the shapes it describes in prose.

## 1. The falsifier: what closes a vertical escalation

| Entry | What closes it |
| --- | --- |
| `VROLE-1` | The admin URL answers the same refusal with the low-privilege session as it does with no session |
| `VROLE-2` | The role value changed in the URL leaves the session's own role unchanged on a re-read |
| `VROLE-3` | The overridden URL answers the same refusal as the unmodified one, and a control header on a permitted path still works |
| `VROLE-4` | The other method on the admin path answers 405 or the same refusal |
| `VROLE-5` | Every spelling of the path answers the rule's refusal, and the router answers the canonical path identically |
| `VROLE-6` | The sub-page refuses without the `Referer` and refuses with it |
| `VROLE-7` | The last step refuses when submitted alone, and the same step succeeds after the earlier steps |

## 2. The requests that worked

| ID | Primitive | Class | Precondition it needs | Shape, where the source gives one | Provenance | Source | Tested against | Result |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| VROLE-1 | The admin function is unlinked and unchecked, so the URL is the only thing between a user and it | authz / vertical | A low-privilege session, and an admin URL disclosed by the bundle, `robots.txt` or a wordlist | Send the admin URL with the low-privilege session: [A: X126 "https://insecure-website.com/admin" captures/x126-portswigger-access-control.md], and the obfuscated form the page's own script leaks to every user [A: X126 "administrator-panel-yb556" captures/x126-portswigger-access-control.md]. The capture prints the URLs and no request line | P | X126 O 2026-12-10 | - | - |
| VROLE-2 | The role is read from a value the caller submits, so the caller submits a different one | authz / vertical | A login or session URL carrying a role or an admin flag, or the same value in a hidden field or a cookie | The two URLs the source prints: [A: X126 "https://insecure-website.com/login/home.jsp?admin=true" captures/x126-portswigger-access-control.md] and [A: X126 "https://insecure-website.com/login/home.jsp?role=1" captures/x126-portswigger-access-control.md], with the three places the value lives named above them [A: X126 "A preset query string parameter." captures/x126-portswigger-access-control.md] | F | X126 O 2026-12-10 | - | - |
| VROLE-3 | The access rule is written against a URL the request can override with a header | authz / vertical | A front end that enforces the URL rule, and an origin framework that honours `X-Original-URL` or `X-Rewrite-URL` | The request the source prints [A: X126 "POST / HTTP/1.1" captures/x126-portswigger-access-control.md] carrying [A: X126 "X-Original-URL: /admin/deleteUser" captures/x126-portswigger-access-control.md], against the rule it walks around [A: X126 "DENY: POST, /admin/deleteUser, managers" captures/x126-portswigger-access-control.md] | F | X126 O 2026-12-10 | - | - |
| VROLE-4 | The rule names the method, so the same URL answers to another one | authz / vertical | A platform rule keyed to one method on an admin path, and a handler that also accepts another | Send the admin action with a method the rule does not name. No request is printed; the source states the behaviour [A: X126 "Some websites tolerate different HTTP request methods when performing an action." captures/x126-portswigger-access-control.md] | P | X126 O 2026-12-10 | - | - |
| VROLE-5 | The rule and the router disagree about what the path is, so the rule never matches | authz / vertical | A front end whose path matching is stricter than the application's | Send the admin path in a form the router accepts and the rule does not: [A: X126 "/ADMIN/DELETEUSER" captures/x126-portswigger-access-control.md], [A: X126 "/admin/deleteUser.anything" captures/x126-portswigger-access-control.md] and [A: X126 "/admin/deleteUser/" captures/x126-portswigger-access-control.md] | P | X126 O 2026-12-10 | - | - |
| VROLE-6 | The admin sub-page is authorized by where the request says it came from | authz / vertical | A sub-page that inspects `Referer` against the admin page instead of the session's role | Send the admin sub-page request with the `Referer` the check wants: [A: X126 "the `Referer` header can be fully controlled by an attacker" captures/x126-portswigger-access-control.md] | P | X126 O 2026-12-10 | - | - |
| VROLE-7 | The multi-step flow checks the first steps and trusts the last | authz / vertical | A confirm or apply step reachable without walking the steps before it | Submit the last step with the parameters the earlier steps would have produced: [A: X126 "An attacker can gain unauthorized access to the function by skipping the first two steps and directly submitting the request for the third step with the required parameters." captures/x126-portswigger-access-control.md] | P | X126 O 2026-12-10 | - | - |

## 3. What separated the paid report from the unpaid ones

**What the escalation reached.** The taxonomy counts three of the nineteen programmes as paying for privilege escalation,
and none of them pays for a page that renders differently. What pays is a low-privilege session that changes data or issues
privilege: a user created, a role granted, a tenant's record written. `VROLE-1` is the cheapest entry to run and the
weakest to report, because a page that answers 200 to the wrong session may be showing nothing worth having. The row a
report should be built on is the one whose control is a state change, and every entry above is written so the last step is
an action rather than a view.

**Whether the session kept the privilege.** An escalation that lasts one request is a bug; one that writes the role into
the session is a takeover. The difference is a re-read after the request, and it is the same test `ACCOUNT-TAKEOVER.md`
applies to a session.

**Which layer owned the decision.** If the front end enforces the rule and the origin honours a header that overrides the
URL, the bug is in the deployment and `VROLE-3` is where it lands. If the application asked the session for its role and
the session was right, the bug is not here: it is a mass-assignment row (`MASS-ASSIGNMENT.md`), where the role was written
by a request that should not have been able to write it. That separation is the reason this file does not carry a "set your
own role in the profile body" entry, which would be the same finding filed twice.

## 4. Reach on a stack we have already mapped (rule 71)

One register row already describes this class on a stack we have mapped, and no class file has named it.

| Register row | What the register already holds | The first request on a mapped target | What the answer tells you | Tested against |
| --- | --- | --- | --- | --- |
| `S14` | SAP Commerce, the Essity report: a client token minted from a published sample secret, and the roles it carries [A: S14 "`ROLE_ADMINGROUP` is the highest privilege level in SAP Commerce" captures/h1-3966705-essity.md], obtained with [A: S14 "POST /authorizationserver/oauth/token HTTP/2" captures/h1-3966705-essity.md] | Ask the token endpoint for a `client_credentials` token with the client the documentation publishes, then call one admin-only OCC route with it and the same route with no token | A token whose claims carry an admin group, answering a route a plain customer cannot, is this class on the estate. The control is the same route with no token and with a customer token, in the same minute | - |

`C59` and `C62`, the two axis rows about an admin surface being restricted by where it is deployed and about function-level
authorization on a merchant admin API, are claimed by `IDOR-ADMIN.md` and are not re-claimed here. A lane working this file
should read those two rows beside it, because the deployment shape and the per-function permission are the same class seen
from the operator's side.

## 5. What this file does not hold

- **Nothing measured.** `CONFIRMED BY: none` for all seven rows, and no lane has run any of them.
- **No role-escalation entry through a request body.** Writing `role` into a profile update is mass assignment, held in
  `MASS-ASSIGNMENT.md`, and filing it here as well would give a lane two falsifiers for one finding.
- **Location-based access control is named by the source and not held.** The bypass is a proxy or a spoofed geolocation
  header, no request is printed, and the falsifier needs a second network position a lane does not control.
- **Horizontal escalation is not here.** `IDOR-ADMIN.md` holds the object-level rows; this file is about reaching a
  function the role was never granted, not about reaching another user's object.

<!-- knowledge-class-axis:begin - generated by scripts/knowledge-class-axis.py from _knowledge/classes/PRIMITIVES.md; do not edit -->
## 6. The class-axis rows for this family

The class axis holds no row for this class yet. Its rows are the file's own, above, and the
missing row is a gap in the axis rather than a pointer this file forgot: it is listed in
`scripts/knowledge-class-axis.py` as unclaimed, so the number of rows nothing reaches is visible.

<!-- knowledge-class-axis:end -->
