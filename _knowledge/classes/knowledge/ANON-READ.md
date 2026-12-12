# Unauthenticated reads - the route the front end hides, the anonymous request, and the control one variable apart

Read this before the first request on a host that publishes an API the storefront only partly calls. It holds the falsifier
that closes an unauthenticated read on a route, the primitives a public source gives for the class, and where the class sits
on a stack this estate has already mapped (rule 71). The technique itself is the class axis: this file is the request, the
control and the verdict, so an attempt can cite a row here and a `SYSTEM-MAP.md` row under rule 61 without re-deriving
either.

**Ids here are local to this file** (`ANON-1` onwards) and do not consume the class-axis `C` space; where a `C` row already
holds the technique, the Source cell names it. Nothing in this file was sent to a target by a public source: every Shape
cell is quoted from a stored capture or says `[A: none]`, and `Tested against` stays blank until a lane measures one.

## 1. The falsifier: what closes an unauthenticated read on a route

Three steps, cheapest first. A lane runs them in this order and each one can end the route.

1. **The route comes from the application's own list.** The front end's bundle, the API's own generated client or the
   programme's published documentation. A path a scanner guessed is not a hidden route: it is a guess that happened to
   answer, and the answer says nothing about what the front end withholds.
2. **The pair, one variable apart.** The same request with no credential at all - no cookie, no `Authorization` header, no
   client token in the query or the body - and then with the account's own credential, inside the same minute. The
   credential is the only variable. A single anonymous answer cannot separate "the route is open" from "the route refuses
   everyone", which is why the authenticated control is not optional.
3. **Read the pair, not the answer.** An anonymous 200 whose body matches the authenticated control is the read. An
   anonymous 401 or 403 with a 200 control closes the route, and that is a result worth writing down. An anonymous 200
   that returns a body the product publishes on purpose - a catalogue, a store list, a currency table - closes the route
   as public by design, not as a miss.

**What closes it:** the anonymous request refused and the authenticated control accepted, on the same route, in the same
minute. **What opens it:** an anonymous 200 carrying the same object the control carries. **What neither does:** an
anonymous answer that never reached the application - an edge page, a redirect, a 5xx - is `unmeasured`, and the next
candidate is the same route from a transport that reaches the application, not the next path in the list.

## 2. The requests that worked

| ID | Primitive | Class | Precondition it needs | Shape, where the source gives one | Provenance | Source | Tested against | Result |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ANON-1 | An endpoint the front end never calls answers without a credential and returns data the front end does not show | authz / hidden route | A host whose API publishes more routes than its storefront calls, and at least one of those routes returning an object rather than a configuration list | No request is printed by the source, which names the class and not the endpoint set: the product [A: S12 "exposes multiple API endpoints to unauthenticated users" captures/cve-2026-24321-cveorg.md] and the data is "not intended to be publicly accessible via the front-end". A lane takes the route list from the front end's own bundle and applies section 1 to each route that returns an object | P | S12 V 2026-02-10, X90 O 2025-07-12, X91 O 2026-12-10 | - | - |
| ANON-2 | The anonymous credential is a client token whose role carries extended rights, so another user's identifier is the only thing standing between the caller and the object | authz / token scope | An OCC-shaped API that issues a client-credentials token to anyone, a client whose role is trusted, and one identifier belonging to another user - a cart guid is the published case | No request line is printed; the access is described as the caller's own: [A: S3 "when I pass the registered user's username and cart guid" captures/sap-community-anon-cart.md] answers with the other user's object, and the reason is the token's role: [A: S3 "your client has ROLE_TRUSTED_CLIENT" captures/sap-community-anon-cart.md]. The control is the same route with the caller's own identifier, which answers the caller's object | P | S3 O 2019-02-08 | - | - |

## 3. What separated the paid report from the unpaid ones

Two separations, both visible in the record rather than argued.

**Withheld by the product, or published on purpose.** A 200 with no credential is the cheapest answer in this work to
collect and the least valuable: a store list, a currency table and a catalogue all answer that way because they are meant
to. The separation is whether the front end withholds the object from the user who can see the route, and the record of
that is the front end's own call list, not a judgement about the payload. A lane that writes up "endpoint answers without
authentication" without that comparison has written a note.

**Which layer served the anonymous read.** If the object arrived from an intermediary that stored a response the origin
meant for one user, the row is `CACHE-DESYNC.md` and its falsifier, not this one: the credential was absent and the
origin was never asked. The published order-read case (`S5`, `S6`) is that shape. This file's reads are the ones the
origin itself answers to a caller with no credential, and a lane that cannot say which layer answered has not measured
either class.

## 4. Reach on a stack we have already mapped (rule 71)

| Where the anonymous read lives | Rows on our stacks that reach it | The first request on a mapped target | What the answer tells you | Tested against |
| --- | --- | --- | --- | --- |
| An OCC route the storefront never calls, on a host whose API is reachable without a token | hybris-occ 13 (read sensitive data from OCC endpoints that need no authentication) | A route taken from the front end's own bundle, sent with no cookie and no token, then the same route with the account's own token inside the same minute | A 200 anonymous carrying the same object as the control is the read; a 401 or 403 anonymous with a 200 control closes the route; a 200 carrying a catalogue, a store list or a configuration block is public by design and closes it too | superdrug, 2026-12-07: 66 anonymous GETs over 65 distinct paths, no token and no cookie, in four batches - the catalogue, CMS, country, currency, store, payment-provider and search families answered 200 as public by design, the user namespace did not, and no 200 carried another user's data (2026-12-07-anonymous-get-sweep.md); superdrug, 2026-12-10: NEGATIVE, clean, on the review collection: the public review DTO on this estate exposes no reviewer identifier because it exposes no review rows at all. (2026-12-10-42-review-dto-owner-identifier.md); superdrug, 2026-12-10: dead as a security finding; holds as a measured record. The anonymous full-content read is real and is now measured (29,899 components, 50 MB, zero credentials, zero internal hosts). The corpus holds no secret. (2026-12-10-43-cms-component-index-29899-of-48902.md) |

## 5. What this file does not hold

- **No verdict behind the one run that reaches it.** `programmes/superdrug/attempts/2026-12-07-anonymous-get-sweep.md`
  asked 88 documented GETs with no token and no cookies, and it carries no `**Verdict.**` paragraph, no `verdict:` line and
  no `## Result` section. `scripts/knowledge-return.py --repo .` refuses it twice for that reason - no verdict, and no
  class row reaching `hybris-occ 13` until this file landed - so this file gives the return edge its reach row and still
  lands nothing: the verdict is the attempt lane's to write, and `_knowledge/AUDIT/OPEN-ITEMS-2026-12-09.md` `K-10` names
  the five attempts it owes.
- **No request printed by a public source.** Both rows are `P`: the sources name the class and describe the access, and
  neither prints a method and a path, so a lane builds the request from the target's own bundle rather than from a payload
  in a page.
- **`hybris-occ 14` is not this class.** Leaking PII into logs and referrers through request URLs is an exposure through a
  side channel, with its own falsifier (a URL that carries the data and a log that records it), and no class file in this
  directory reaches it yet. Writing it here would give a lane two falsifiers in one file and the stack row a reach entry
  that does not describe it.

<!-- knowledge-class-axis:begin - generated by scripts/knowledge-class-axis.py from _knowledge/classes/PRIMITIVES.md; do not edit -->
## 6. The class-axis rows for this family

The axis holds 2 rows for this class. Generated from `_knowledge/classes/PRIMITIVES.md` so a lane
does not have to know the axis to find them; the sections above teach how to work them, and each
row's own `Tested against` cell says what has been measured on it.

- `C64` - authn / identity - An authenticated route answers without a session, and its siblings in the same file do not
- `C65` - authz / object properties - The machine-readable twin of a public page serialises the whole record, so the API carries keys the page never renders

<!-- knowledge-class-axis:end -->
