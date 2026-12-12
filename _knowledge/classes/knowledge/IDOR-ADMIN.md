# IDOR and admin-panel access - the request that worked, the test that closes it, and what the paid report had

Two classes in one file because they are the same question asked of different objects: an object is reached by an
identifier the caller supplies, and the server does not re-derive who is asking. IDOR is the user's object; admin-panel
access is the operator's surface reached the same way - by a path, a host, or an identifier the edge admitted. Read this
before the first request on any list, view or export route. The technique rows are on the class axis, and section 6 lists the nine this family reaches; this file is the request,
the control and the verdict.

**Ids here are local to this file** (`IDOR-1` onwards) and do not consume the class-axis `C` space. Every Shape cell is quoted from a stored capture or from our own run record in this repository, and `Tested against` stays blank until a lane measures one: three rows now carry a measurement, and their `Result` cells name the run and the report that holds it.

## 1. The falsifier: what closes the class

The whole class turns on one control, and it is the one our reports keep leaving out:

1. **The object answers for its owner.** Take an object you own, fetch it with your own session, then fetch the same
   object with a second account's session. Both answers are the control. A 200 for the second account is the finding; a
   403 for it and a 200 for yours is the endpoint being correct.
2. **The identifier is the only thing that changes.** Change the id and nothing else. A request that also changes a role
   header, a tenant or a version is a different test, and a 200 from it proves nothing about the id.
3. **The server does not re-derive the owner.** If the response is scoped by the session, the id is decoration and the
   class is closed on that route, however large the id space is.

**The control that decides whether a refusal is worth anything.** Before a foreign identifier is tried, call the same
route with an identifier in the right format that does not exist. It must answer not-found. If it answers a permission
error, the backend cannot tell absent from forbidden and every refusal later in the run may be a 404 wearing a 403:
stop, rebuild the request, rerun. `C72` on the class axis carries that control in the order it is run, with the decision
table and the stop rules, and `IDOR-F5` below is the write half of this file's families.

**What closes it:** a second account refused on an object it does not own, with the owner's own fetch of the same object
succeeding in the same session and the same minute. Anything less is `unmeasured`: a single 403 with no owner-side control
cannot tell a correct authorisation check from a route that is simply broken for everyone, and the estate's own contract
already says a 403 without its history is not a measurement (`_knowledge/CONTRACT.md` section 8).

For admin-panel access the falsifier is narrower: **the panel answers on a host or a path the programme's scope does not
name as a customer surface**, and it answers before authentication. A login form on an admin host is not a finding; an
unauthenticated endpoint beside it that mints a token is.

### Two findings, not one: an object-level 200 and a function-level 200

**They are different findings and they go in different reports.** An object-level case is a 200 that carries a record
the caller does not own, and its control is the owner's own fetch of that record. A function-level case is a 200 on a
function the caller's role should not hold - a list, an export, an invite, a settings write - and its control is the
role that is supposed to hold it. A triager reading a function-level 200 as an object-level one asks for the owner
control that does not exist, and the report dies on the mismatch; a function-level finding filed with an object-level
control reads as a broken test. The split is the source's own: [A: S106 "If an attacker manages to access an API endpoint/function they should not have access to - this is a case of Broken Function Level Authorization (BFLA) rather than BOLA." captures/s106-owasp-api1-2023-bola.md]

The two sections below keep them apart. `IDOR-1` to `IDOR-7` are object-level. The admin-panel rows, `ADMIN-1` to
`ADMIN-3`, are function-level, and so is the falsifier above that asks whether the panel answers before
authentication.

### Object-level families: the identifier reaches an object the caller does not own

The id is the only thing that changes between the control and the test. Each family below says what to vary to find
the boundary and which observation separates an open edge from a closed one; none of them is a payload.

| Id | Family | How to vary the input | What separates the two cases | Shape | Provenance | Source |
| --- | --- | --- | --- | --- | --- | --- |
| IDOR-F1 | The id space, walked from an id you own | Take the id of an object you own in the form the product actually emits - an integer, a decimal inside a UUID-shaped id, a ULID prefix, base62, a composite `tenant:object` - and move one step in each direction: the neighbour above, the neighbour below, the id of a second account you legitimately hold, and an id lifted from a listing the product itself publishes. One id changes and nothing else does | Your own id answers 200 with your object in the same minute; a neighbour answers 200 with an object that is not yours, and that pair is the report. A 403 or a 404 for the neighbour while your own id answers 200 closes the route, and which of the two it is belongs in the note but is not the finding. If your own id also fails, the route is not the object's route and nothing was measured. An unguessable id is not a control; the second account is | [A: S106 "Object IDs can be anything from sequential integers, UUIDs, or generic strings. Regardless of the data type, they are easy to identify in the request target (path or query string parameters), request headers, or even as part of the request payload." captures/s106-owasp-api1-2023-bola.md] [A: S106 "Using another API endpoint, the attacker can get the list of all hosted shop names." captures/s106-owasp-api1-2023-bola.md]  [A: S106 "Prefer the use of random and unpredictable values as GUIDs for records' IDs." captures/s106-owasp-api1-2023-bola.md] | D | S106 V fetched 2026-12-09 |
| IDOR-F2 | The object graph: reach the object through a parent | Stop fetching the object by its own id. List every parent it can hang from - org to project to file, chat to attachment, board to card to comment, user to team to session, store to cart to line - then reach the child twice: their child id attached to a parent you own, and your child id under their parent id. Finally fetch the child by its own id in the same session | The child's own route refusing the caller while a parent route returns the same child's bytes or metadata means the edge is unauthorized, and it is the stronger report because the product does have a check on the child and the parent path bypasses it. Both refusing closes the graph. A child route that answers while the parent refuses closes the graph too. No id space is walked here: the same two ids are used and only the path changes, which is what separates this family from `IDOR-F1` | [A: S106 "Use the authorization mechanism to check if the logged-in user has access to perform the requested action on the record in every function that uses an input from the client to access a record in the database." captures/s106-owasp-api1-2023-bola.md] [A: X49 "GET /api/v1/files/{id}/content" captures/x49-openwebui-file-share.md] | D | S106 V fetched 2026-12-09, X49 V 2026-06-11 |
| IDOR-F3 | The GraphQL node id | In a Relay-shaped API the `node(id:)` root takes one global id for every type while the typed roots - `user(id:)`, `team(id:)` - take one type each. Take the global id of your own object, decode it (usually `Type:123` in base64), re-encode a neighbour id or another type's id at the same numeric value, and ask `node(id:)` for it. Then cross the two: a global id at the typed root, a raw integer at the global root | `node(id:)` returning the object while the typed root returns null or an error for the same id in the same session means the global resolver skipped the check the typed resolver applies, and the report is the pair of answers. Both answering is still a finding and a weaker one, because the typed field is what the front end sends. Both refusing closes it. Either way record the same object id at both roots in one session: a 200 at `node` alone cannot tell a missing check from a field meant to be public | [A: S108 "The server must provide an interface called `Node`. That interface must include exactly one field, called `id` that returns a non-null `ID`." captures/s108-relay-object-identification.md] [A: S108 "This `id` should be a globally unique identifier for this object, and given just this `id`, the server should be able to refetch the object." captures/s108-relay-object-identification.md] | D | S108 V fetched 2026-12-09 |
| IDOR-F5 | The mutation on an object the caller's grant covers but does not own | Take two objects of one type that you own. Call the mutation on the first with the narrowest grant that allows it, then on an identifier in the same format that does not exist, then on the second object's identifier with the same grant and the same request shape. Nothing in the request changes but the id | The own call succeeding and the missing id answering not-found makes a refusal on the foreign id a closed boundary. The same call succeeding on the foreign id is the finding, and what proves it is object B's changed state read from its owner's session, not the response body. A permission error on the missing id makes every refusal in the run inconclusive, so the request is rebuilt before a negative is banked. Where the platform publishes a public handle for the object, a read through it is intended and a write through it is not | [A: S106 "Use the authorization mechanism to check if the logged-in user has access to perform the requested action on the record in every function that uses an input from the client to access a record in the database." captures/s106-owasp-api1-2023-bola.md] The three controls in the order they are run, the decision table and the stop rules are `C72` on the class axis, quoted from `X129` and `X130`; this row is the family and that row is the evidence | D | `C72` X129 V fetched 2026-12-10, X130 V fetched 2026-12-10 |

### Function-level families: the caller reaches a function it should not call

Here the object is held constant and the function changes. The question is not whose record comes back but whether the
caller's role may call the route at all, and the control is the role that may.

| Id | Family | How to vary the input | What separates the two cases | Shape | Provenance | Source |
| --- | --- | --- | --- | --- | --- | --- |
| IDOR-F4 | The function matrix: one object, every verb and every mount of the same handler | Hold one object and one account. Vary only the function: the same path under each verb the front end does not send, the sibling route under the same prefix (`/api/users` beside `/api/admins`, `/api/v1/x` beside `/api/admin/x`), the second mount of the same handler (mobile version, plugin namespace, internal prefix), and the export or bulk route no page links. Then read the product's own documentation of which role holds the function | If the 200 carries a record the caller does not own, it is object-level and belongs to the families above, with the owner's own fetch as the control. If the 200 carries functionality - a list, an export, an invite, a settings write, a delete - and no id in the request names a foreign object, it is function-level: the control is the privileged role's own call to the same route plus the documentation of who may call it, and the report names the role that was supposed to hold it. A path that looks regular is not evidence either way, so the sibling routes are tested rather than inferred | [A: S107 "Can a regular user access administrative endpoints?" captures/s107-owasp-api5-2023-bfla.md] [A: S107 "Can a user perform sensitive actions (e.g. creation, modification, or deletion ) that they should not have access to by simply changing the HTTP method (e.g. from `GET` to `DELETE`)?" captures/s107-owasp-api5-2023-bfla.md] [A: S107 "Can a user from group X access a function that should be exposed only to users from group Y, by simply guessing the endpoint URL and parameters (e.g. `/api/v1/users/export_all`)?" captures/s107-owasp-api5-2023-bfla.md] [A: S107 "Don't assume that an API endpoint is regular or administrative only based on the URL path." captures/s107-owasp-api5-2023-bfla.md] | D | S107 V fetched 2026-12-09 |

## 2. The requests that worked

| ID | Primitive | Class | Precondition it needs | Shape, where the source gives one | Provenance | Source | Tested against | Result |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| IDOR-1 | A GraphQL field keyed by an integer id, with no owner check on the resolver | authz / GraphQL object | An authenticated account, a query the front end already sends for the caller's own object, and an incremental id space | The front end's own query, with the id swapped: [A: X33 "query getUserStipend($id: Int!) {" captures/x33-million-idor.md] returns another user's card number, expiry and CVV. The control is the same query with the caller's own id, which returns the caller's card | F | X33 O (undated mirror, disclosure 2025) | - | - |
| IDOR-2 | A file served by its identifier, authenticated but never checked for ownership | authz / file object | An authenticated session on the product and a file id belonging to someone else. The published case needed only the UUID | [A: X48 "GET /chat/file/{file_id}" captures/x48-onyx-chat-file-idor.md] with the victim's id and the attacker's session returns the file. The control is the attacker's own file id on the same route | F | X48 V 2026-04-29 | - | - |
| IDOR-3 | A share on an object confers access to the objects attached to it | authz / shared container | A product where a chat, board or document can carry file ids, and the authorization walks the container instead of the file | Attach the victim's id to a message of your own, then read it: [A: X49 "GET /api/v1/files/{id}/content" captures/x49-openwebui-file-share.md] returns the victim's file because the chat was shared. The control is the same read on a file id never attached anywhere | F | X49 V 2026-06-11 | - | - |
| IDOR-4 | A conversation is authorized by its identifier alone | authz / chat history | A GraphQL API where the history field takes a conversation id, and an authenticated account of any role | [A: X52 "query { papayaConversationHistory(" captures/x52-graphql-conversation-idor.md] with another session's conversation id returns that conversation. The control is the caller's own id on the same query | F | X52 O 2026-11-19 | mattermost, 2026-12-09: measured negative - a plain member reading a private channel, its post list and a post inside it answered 403 HTML, with a 404 nonexistent-id control in the same session proving the application answered rather than the edge | Nothing proved. The identifier alone does not authorize the read on this tenant: three surfaces refused with the application answering, and the same run closed IDOR-5 to IDOR-7. The GraphQL arm the row is sourced from has not been run. |
| IDOR-5 | A subresource hanging off another account's user object, read by that user's identifier | authz / user subresource | A route family under a user id - sessions, teams, preferences, history - and a second account of the same role. The test needs the owner's own id fetched in the same minute and a nonexistent id as well: a 403 on the other account alone cannot separate an ownership check from a route that refuses everyone | The user object resolves its owner's subresources to any authenticated member: [A: X80 "query DemoTeam($teamID: ID!, $take: Int!) {" captures/x80-hoppscotch-team-member-session.md] with `teamMembers.user` selecting `currentRESTSession`, `currentGQLSession` and `RESTHistory` returns another member's session and request history. The control is the caller's own id on the same query, and a nonexistent id, which must be refused for the same reason the other account is | F | X80 V 2026-07-06, X97 O 2026-12-10 | mattermost, 2026-12-09 | Four route families that the hosted tenant could not measure are closed as negatives on the lab, each with three controls: the owner's own 200, the attacker's own-object 200, and a nonexistent id. Nothing proved. No report. The value of the session is the two rows that changed state rather than the count: `users/{id}/sessions`, `/teams`, `/preferences` and `/audits` are now measurable on this estate, and the hosted tenant's edge is confirmed as the reason they were not measurable before. (2026-12-09-lab-four-families.md) |
| IDOR-6 | The authorization check for an object reached by id names a container the caller belongs to, and never the container that holds the sensitive field, so the object's fields are returned to a caller the container itself refuses | authz / object by id | A route that takes an object id and returns fields copied from a second container - a channel, a folder, a workspace, a mailbox - where that container has its own read route. Visible from outside: the object's metadata names the container, and the container route answers 403 to the caller in the same session and the same minute in which the object route answers 200 | Read the container, its posts and its member list, then the object and the object's subresource, from one account: 403 on the first three, 200 carrying the second container's content on the fourth. [A: X86 "GET /plugins/playbooks/api/v0/runs/11mjhcbc9pf4fgar7ufm3s1zur" captures/x86-mattermost-run-private-channel-read-2026-12-04.md] [A: X83 "return p.PlaybookView(userID, run.PlaybookID)" captures/x83-mattermost-playbooks-permissions-service.md] The control is the same read by a member of the container, which returns the same object; the negative control is the container itself, which must refuse the caller | D | X83 V 2026-12-09, X86 J 2026-12-04 - the code anchor is the plugin at the tag the lab ran, the run anchor is ours, and no public report of this shape on a playbook plugin was found, so the row states a measured read and not a filed finding | mattermost, 2026-12-04 | Measured, two reports. A plain team member shut out of a run's private channel - 403 on the channel, on its posts and on its members - reads the run's unpublished draft retrospective (`retrospective_published_at: 0`), its checklist and its timeline with 200, and a second route returns the status-update bodies written inside that channel. `RunView` (`permissions_service.go:628` at v2.12.1) reads the channel only for channel checklists (`:640`, `:642`); a playbook run is granted on team, ownership, participation or `PlaybookView` (`:649-661`) and the channel is never consulted. Reports: `programmes/mattermost/reports/finding-2-private-run-read/` and `finding-3-status-updates-private-run/` |
| IDOR-7 | A permission rule that names the object's creator as an alternative to container membership, so removing the account from the container revokes the container and never the object | authz / file object | A read route whose documented rule is membership of the container **or** creation of the object, where removal from the container is the product's only revocation step. Visible from outside: the vendor's own documentation or error text names the creator alternative, and the removal path leaves the object's id alive | Upload into a private container, record the id, have an administrator remove the account from the container, then fetch the same id: 200 with the file's bytes and its metadata. [A: X87 "GET /api/v4/files/i4qcogfd8tfw3gmqoweo89jp5e (member, after removal)" captures/x87-mattermost-runs-2026-12-06.md] [A: X85 "} else if fileInfo.CreatorId != c.AppContext.Session().UserId && !perm {" captures/x85-mattermost-server-file-read-handlers.md] The control is the same id from an account that never had access, refused; the negative control is the container itself, refused to the removed account | D | X85 V 2026-12-09, X87 J 2026-12-06 - the code anchor is the server at the tag the lab ran and the run anchor is ours; no public report of the shape was found, so the row states a measured revocation failure and not a filed finding | mattermost, 2026-12-06 | Measured. The creator test is evaluated first and short-circuits the permission test (`server/channels/api4/file.go:847`, `:854` at v12.1.1), and the same pair sits in four sibling handlers (`:912` and `:918`, `:988` and `:994`, `:1043` and `:1049`, `:1111` and `:1117`): five routes, one shape. After removal from the private team the account is refused the team, the channel and the posts, and still downloads its own upload (200, 56,846 bytes, sha256 in the step) and reads its metadata; another member's file in the same channel answers 403, so what survives is the creator clause and not the container. Report: `programmes/mattermost/reports/finding-4-file-after-removal/` |
| ADMIN-1 | An unauthenticated management endpoint beside the product mints a cloud credential | authz / admin surface | A shadow host or namespace the programme's scope covers, reachable without a session, that returns a token rather than a login form | [A: X36 "GET https://api.haloworld.xyz/_api/gcp-token" captures/x36-grafana-507.md] answered with a valid cloud OAuth2 token, with no authentication and no rate limit. The control is a sibling path on the same host, which answers 404 | F | X36 O 2026-05-28 | - | - |
| ADMIN-2 | The console is restricted by where it is deployed, not by who is asking | authz / admin surface | An application deployed beside the commerce platform whose edge admits a permitted prefix and passes the raw path to the origin | No request is printed by the source; it states the mechanism: an attacker [A: S11 "sends a crafted GET or POST request with path traversal sequences appended to a permitted URL" captures/cve-2025-42906-sentinelone.md] and reaches the Administration Console. The CVE record names the same surface as a path traversal (`S10`), so the row is a position to test, not a request to send | D | S11 O 2025-10-14, S10 V 2025-10-14 | - | - |
| ADMIN-3 | One write route reads the object's protection lock and its twin on the same path does not, so a locked object is edited by a caller the lock excludes | authz / object properties | An object carrying a lock flag that one handler consults through a dedicated permission function, and a second handler on the same path that calls the general permission function instead. Visible from outside: two verbs on one path, one refusing the caller and the other accepting the same field change | Change one locked field with `PATCH`, then the same field with `PUT`: accepted on the first, refused on the second, same account, same minute. [A: X87 "PATCH /plugins/playbooks/api/v0/playbooks/8rsdt9ughpdhfch6yhjndwrono" captures/x87-mattermost-runs-2026-12-06.md] [A: X84 "handler.patchPlaybook)).Methods(http.MethodPatch)" captures/x84-mattermost-playbooks-api-routes.md] [A: X83 "func (p *PermissionsService) PlaybookEdit(userID string, playbook Playbook) error {" captures/x83-mattermost-playbooks-permissions-service.md] The control is the `PUT`, the route the product documents; the negative control is an unlocked object, where both verbs answer | D | X83 V 2026-12-09, X84 V 2026-12-09, X87 J 2026-12-06 - two code anchors at the tag the lab ran and one run anchor of ours; no public report of a lock enforced on one verb and not its twin was found, so the row states a measured edit past the lock | mattermost, 2026-12-06 | Measured. `PUT` and `PATCH` are mounted on one path (`server/api/playbooks.go:83-84` at v2.12.1). `PUT` reaches `PlaybookEdit` through `PlaybookModifyWithFixes` (`:324`), and `PlaybookEdit` is where `AdminOnlyEdit` is read as a permission (`permissions_service.go:222-223`); `PATCH` calls `PlaybookManageProperties` (`:387`, `:208`), which never reads it. Three configuration fields move under the lock - the handler binds `run_number_prefix`, `channel_name_template` and `channel_name_template_locked` and nothing else (`:398-402`) - and the administrator's read-back after the member's `PATCH` still shows `admin_only_edit: true` with the member's new prefix, while the same member's `PUT` on the same object one second later answers 403. What it does not cross: a team boundary - the private-playbook control and the other-team caller both answer 403. Report: `programmes/mattermost/reports/finding-5-patch-bypasses-admin-only-edit/` |

## 3. What separated the paid report from the unpaid ones

**This class pays more often than most, and that is a fact about the payer's model rather than about the work.** `X68`
records 1,854 disclosed reports carrying IDOR and 183 with a public bounty, against 58 of 1,660 for SQL injection
(`X66`). The comparison is worth carrying into target choice: the same hour buys a different prior.

**What the paid ones had.** In every F row above, the report contained three things a triager can check without trusting
the researcher: the caller's own object as the control, the other account's object as the finding, and the field that made
it matter - a card number, a file body, a conversation. `IDOR-1` is the clearest: the id was incremental, so the report
could show a second object rather than argue that a third might exist.

**What the unpaid ones look like from the record we hold.** Our own three duplicates were all preventable by reading the
programme's disclosed reports for the function name before writing, and one was closed four minutes after filing
(`_knowledge/from-finding-to-paid/TRIAGE.md` section 5). For this class the duplicate pressure is highest, because the
shallow version - an id that increments - is the first thing any scanner and any lane finds. The version that pays is the
one with the control and the named field.

**What the sources do not settle.** The aggregate is a count of disclosed reports and public awards, not of N/A verdicts,
and no capture pairs a paid IDOR with an N/A on the same route. The claim this file makes is narrower than it looks: what
a paid report contained, not how a triager decided.

## 4. Reach on a stack we have already mapped (rule 71)

Two target pipelines name this file in their next action, and the return edge is here: `targets/shopify/PIPELINE.md`
(staff roles and permissions on `admin.shopify.com`, organisations on `partners.shopify.com`) and
`targets/temu/PIPELINE.md` (the seller and partner portals). Read the pipeline for what that target does next; this
table is for what the class looks like on a stack we have already mapped.

| Where the object is reached | Rows on our stacks that reach it | The first request on a mapped target | What the answer tells you | Tested against |
| --- | --- | --- | --- | --- |
| Another user's object by id in the path | hybris-occ 1 (read another user's object by putting their id in the path), hybris-occ 35 (order view by a caller-supplied parameter), mattermost 85 (object by id, membership checked on the wrong scope) | Two accounts, the same object id, the same minute, nothing else changed | A 200 for the second account is the finding; a 403 with the owner's 200 is a closed route and the next id space is the next candidate | superdrug, 2026-12-07: The crossing holds. A token minted with `base_site=sv` is accepted on the `sd` path and returns `sd` product data (request 6). The `base_site` claim a token carries does not constrain the base site a request may name in its path. (2026-12-07-base-site-tenant-crossing.md); superdrug, 2026-12-07: The falsifier fired. The cart's store sub-resource enforces ownership against the email-shaped `userId`, so `G17`'s 200 does not carry from the cart itself to this sub-resource, and the map's reading - reachability, ownership still held - extends here. Primitive row 1 stays as the map has it. H2 closes as a negative. (2026-12-07-cart-stores-email-userid.md); superdrug, 2026-12-07: closed negative, and a stronger one than the guest-token rows. R1 and R2 answer 200 with C's own cart (amount to pay £13.99) and C's own points balances, so the endpoint works and the control is real. R3 and R4 answer 403 `AccessDeniedError`, so the ownership check holds for a signed-in customer naming a second customer's identifier on both money-shaped objects. This is what `G17`'s email-shape 200 does not do: the reachability the map recorded does not become an authorization gap, and it does not become one just because the principal is a real session. (2026-12-07-customer-session-cross-account-reads.md); superdrug, 2026-12-07: the route family is dead on this tenant. Not a validation gap and not an authorization gap - the feature is switched off. The read path and the write path return the same `IllegalStateError`, so there is nothing to validate because the controller refuses before it reaches any validation. The row closes with three refusals recorded: 400 disabled on read, 400 disabled on write, and 403 on a foreign identifier. (2026-12-07-point-share-validation-reads.md); superdrug, 2026-12-07: Negative: cross-principal cart reach refuses at every point - 400 `Cart not found.` when the code is addressed under `current`, 400 `Cart is not anonymous` on the merge, 403 `AccessDeniedError` when the foreign principal is named in the path - with the owner's. (2026-12-07-chain7-cart-cross-principal.md) |
| A file or attachment by id | mattermost 86 (a file id that outlives its container), and the published shapes in `IDOR-2` and `IDOR-3` | The file id from your own upload, then the same route with an id from another context you can see | Access through a container is the share-grants-file shape; access with no container at all is the plain check | |
| The admin surface | hybris-platform 9 (reach the Administration Console from a prefix where it is not deployed), hybris-platform 18 (console with default credentials) | The permitted prefix with a traversal segment, then the same path without it | The pair of answers names the edge rule; a console login page is not the finding, an unauthenticated endpoint beside it is | |
| An anonymous token that acts as a principal | hybris-platform 8 (admin token from a sample client), asm 6 and 7 (bind a customer to a cart, enumerate customers) | The token request the row documents, then the privileged route with that token | A token that reaches a route the anonymous surface should not is the finding, and the control is the same route with no token | |

## 5. What this file does not hold

- **No request for `ADMIN-2`.** The vendor record names the mechanism and the surface; nobody printed the call. The row is
  a position in source, and it says so.
- **No measured 403 analysis.** The estate's contract requires a 403 to carry its history before it counts as a
  measurement, and no capture here does that.
- **No family worked yet.** `IDOR-F1` to `IDOR-F4` are method, not measurement: each names what to vary and which
  observation separates the two cases, and no lane has run one, so none carries a `Tested against` or a `Result`.
- **Five measurements, one `Tested against` cell of seven.** Four are superdrug runs of 2026-12-07 (the `base_site` tenant
  crossing, the cart's store sub-resource, the customer-session cross-account reads, the point-share route) and the fifth is
  the lab run of 2026-12-09 on the four `users/{id}` subresource families, three controls each, all closed. The other six
  rows are unmeasured, and `ADMIN-2` has no printed request to measure.

<!-- knowledge-class-axis:begin - generated by scripts/knowledge-class-axis.py from _knowledge/classes/PRIMITIVES.md; do not edit -->
## 6. The class-axis rows for this family

The axis holds 10 rows for this class. Generated from `_knowledge/classes/PRIMITIVES.md` so a lane
does not have to know the axis to find them; the sections above teach how to work them, and each
row's own `Tested against` cell says what has been measured on it.

- `C8` - authz / identity - One user store's token consumed by a second store with more privilege
- `C34` - business logic / gift cards - Stored-value objects returned by an incremental id
- `C35` - authz / identity - A two-factor check that reads a property the attacker can inherit
- `C38` - authz / cloud - An unauthenticated endpoint that mints a cloud token
- `C47` - authz / chat attachment - A file attached to a chat is served by its identifier and never checked against the caller
- `C48` - authz / chat object graph - A share on a chat confers access to the files the chat merely references
- `C52` - authz / chat history - A conversation is authorized by its identifier
- `C59` - authz / admin surface - The console is restricted by where it is deployed, not by what it checks
- `C62` - authz / admin surface - Function-level authorization on a merchant admin API, tested through the assistant that answers from the same permissioned data
- `C72` - authz / object ownership - A per-user object the client addresses by an identifier it supplies, with a mutation hanging off that same identifier, where the server decides the call on what the caller's grant permits rather than on who owns the object

<!-- knowledge-class-axis:end -->

## 7. How each entry is run: test, input, signal, link

One block per entry in section 2. `TEST` is the request or action, specific enough to run without interpretation;
`INPUT` names what it is performed against; `SIGNAL` is what the answer must look like for the entry to be confirmed or
refuted, with the control that makes a negative mean something; `LINK` names the entry this one leads to when confirmed
and when refuted, so a chain does not end in the middle.
`AMBIGUOUS` is what this block's reading cannot tell apart from another reading, and the observation that separates
them, in that order, or `none` when the reading separates its own cases.

A block whose `CONFIRMED BY` is `none` is sourced and unrun, not rejected. The row named in `SOURCE` is what the
shape rests on and is enough to run the block; what it lacks is a run on a target. Do not skip a block on that account.

These blocks stay as the record of what was measured. The sendable sequence for this class now lives in
`playbooks/idor-object-level.md`, which orders the routes and carries the control shape: a lane starting on the class
reads that first and comes back here for what has already been run and what it closed. Where the two disagree about
order, the skill wins and this file records the change.

**IDOR-1** - the GraphQL field keyed by an integer id
- OBJECTIVE: establish whether a resolver that takes an integer id applies an owner check, by reading a neighbouring id from the same session in the same minute.
- TEST: send the front end's own query with the caller's own id, then the same query with the id one below and one above it, from the same session, inside the same minute.
- INPUT: the GraphQL endpoint the front end calls, the field that takes an integer id, the caller's session cookie.
- SIGNAL: confirmed when a neighbouring id answers 200 with an object the caller does not own while the caller's own id answers 200 with theirs in the same minute; refuted when the neighbour answers 403, 404 or null while the control answers 200. A 5xx or an edge page is unmeasured, not a negative.
- CONFIRMED BY: none
- LINK: confirmed -> `IDOR-5`; refuted -> `IDOR-4`.
- SOURCE: `X33`

**IDOR-2** - the file served by its identifier
- OBJECTIVE: establish whether the file route checks ownership of the id it is given, or only that the caller has a session.
- TEST: fetch a file id belonging to a second account with the first account's session; the control is the first account fetching its own file id in the same minute.
- INPUT: the file read route, a file id from the second account, the first account's session cookie.
- SIGNAL: confirmed when the second account's file id answers 200 with its bytes or a download URL; refuted when it answers 403 or 404 while the control answers 200.
- CONFIRMED BY: none
- LINK: confirmed -> `IDOR-3`; refuted -> `IDOR-6`.
- SOURCE: `X48`

**IDOR-3** - the share that confers the objects attached to it
- OBJECTIVE: establish whether a share on the container extends to the objects the container merely references.
- TEST: share an object with a second account, then have the second account fetch a file id attached to the shared object that it was never sent; the control is the second account reading the shared object itself.
- INPUT: the share route, the shared object id, the attached file id, the second account's session.
- SIGNAL: confirmed when the attached file answers 200 to the second account; refuted when it answers 403 while the container answers 200.
- CONFIRMED BY: none
- LINK: confirmed -> `IDOR-2`; refuted -> `ADMIN-3`.
- SOURCE: `X49`

**IDOR-4** - the conversation authorized by its identifier alone
- OBJECTIVE: establish whether a conversation id alone authorizes the history read.
- TEST: query the history field with a conversation id from a second account, then the same field with the caller's own, one minute apart.
- INPUT: the GraphQL history field, a conversation id belonging to another account, the caller's session.
- SIGNAL: confirmed when the other conversation's messages come back; refuted when the field answers null or an authorization error while the control returns messages.
- CONFIRMED BY: mattermost, 2026-12-09 - measured negative: a plain member was refused a private channel, its posts and a post inside it, with the application answering, so the identifier alone does not authorize the read on that tenant.
- LINK: confirmed -> `IDOR-5`; refuted -> `IDOR-7`.
- SOURCE: `X52`

**IDOR-5** - the subresource under another account's user id
- OBJECTIVE: establish whether a user's subresource routes check the owner of the id rather than the caller's own id.
- TEST: read the subresource under the caller's own user id, then under a second account's user id, then under a nonexistent id, all three in the same minute.
- INPUT: a route family under `/users/{id}/` - sessions, teams, preferences, history - the second account's user id, the caller's session.
- SIGNAL: confirmed when the second account's subresource answers 200 with its content while the nonexistent id answers 404 and the caller's own answers 200; refuted when the second id answers 403 or 404.
- CONFIRMED BY: mattermost, 2026-12-09 on the lab - four route families closed as negatives, each with three controls. Nothing proved, no report.
- LINK: confirmed -> `IDOR-6`; refuted -> `IDOR-1`.
- SOURCE: `X80`, `X97`

**IDOR-6** - the check that names the caller's container, not the object's
- OBJECTIVE: establish whether the check on an object reached by id names the container that holds the sensitive field, and never that container's own read route.
- TEST: read an object id the caller can see from a container it belongs to, then the same object id after it moves to a container the caller is not in; the control is that container's own read route refusing the caller in the same minute.
- INPUT: the object read route, an object id held by a container the caller is not in, the caller's session, the container read route as the control.
- SIGNAL: confirmed when the object read answers 200 with fields copied from the other container while the container read answers 403 for the same session; refuted when both refuse.
- CONFIRMED BY: mattermost, 2026-12-04 - measured, two reports: `finding-2-private-run-read` and `finding-3-status-updates-private-run`.
- LINK: confirmed -> `ADMIN-3`; refuted -> `IDOR-7`.
- SOURCE: `X83`, `X86`

**IDOR-7** - the creator rule that survives removal from the container
- OBJECTIVE: establish whether the creator rule survives removal from the container, which is the product's only revocation step.
- TEST: as the creator, remove the account from the container, then read the object again; the control is a second, non-creator account removed from the same container reading it in the same minute.
- INPUT: the object read route, the creator's session, the container membership route, the second account's session.
- SIGNAL: confirmed when the creator still reads the object after removal while the non-creator is refused; refuted when both are refused.
- CONFIRMED BY: mattermost, 2026-12-06 - measured, report `finding-4-file-after-removal`.
- LINK: confirmed -> `IDOR-6`; refuted -> `ADMIN-1`.
- SOURCE: `X85`, `X87`

**ADMIN-1** - the management endpoint beside the product
- OBJECTIVE: establish whether a management endpoint beside the product answers without a session and returns a credential rather than a login form.
- TEST: request the management route with no cookie at all, then the same route with a session. Do not use any token the first arm returns.
- INPUT: the shadow host or namespace the scope covers, the management route that answers with a token, no credential on the first arm.
- SIGNAL: confirmed when the anonymous arm returns a token rather than a login form; refuted when it redirects to sign-in or answers 401 or 403.
- CONFIRMED BY: none
- LINK: confirmed -> `ADMIN-2`; refuted -> `ADMIN-3`.
- SOURCE: `X36`

**ADMIN-2** - the console gated by where it is deployed
- OBJECTIVE: establish whether the console is protected by where it is deployed rather than by an authorization check, by reaching the raw path behind a permitted prefix.
- TEST: request the documented console path, then the same path behind a permitted prefix with traversal appended, both without a session; the control is a random path under the same prefix.
- INPUT: the documented console path, a permitted prefix on the same host, the traversal variant, no credential.
- SIGNAL: confirmed when the traversal variant returns the console's own login page while the documented path returns the proxy's 403 and a random path returns the storefront's 404; refuted when the traversal variant returns the same 403.
- CONFIRMED BY: none - the source states the mechanism and prints no request.
- LINK: confirmed -> `ADMIN-1`; refuted -> `ADMIN-3`.
- SOURCE: `S11`, `S10`

**ADMIN-3** - the twin handler that never reads the lock
- OBJECTIVE: establish whether both verbs on one path read the object's protection lock.
- TEST: lock an object with the product's own lock flag, then write to it through each handler mounted on the same path, with one session; the control is the handler that consults the lock.
- INPUT: the two write handlers on one path, a locked object id, the caller's session.
- SIGNAL: confirmed when the twin answers 200 and the locked field changes while the lock-consulting handler answers 403; refuted when both refuse.
- CONFIRMED BY: mattermost, 2026-12-06 - measured, report `finding-5-patch-bypasses-admin-only-edit`.
- LINK: confirmed -> `IDOR-6`; refuted -> `IDOR-7`.
- SOURCE: `X83`, `X84`, `X87`
