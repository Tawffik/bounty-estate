# Mass assignment - the request that worked, the test that closes it, and what the paid report had

Read this before the first request on any create or update route that takes a JSON body: profile, address, settings,
membership, organisation. Mass assignment is one line of server code missing - the model binds the whole body instead of
the fields the form sends - and it is the cheapest privilege escalation on a modern API. The technique row is `C21` on the class axis, claimed there by `BUSINESS-LOGIC.md`, which is why section 6 says this
family holds no row of its own; this file is the request, the field and the verdict.

**Ids here are local to this file** (`MA-1` onwards) and do not consume the class-axis `C` space. Nothing here was sent to
a target: every Shape cell is quoted from a stored capture, and `Tested against` stays blank until a lane measures one.

## 1. The falsifier: what closes mass assignment on a route

1. **Read the legitimate body first.** Send the request the front end sends, unchanged, and record the fields. That is the
   allowlist the application intends, and everything below is measured against it.
2. **Add one field the form does not send, and one that must not be settable.** A field like `role`, `points`, `balance`,
   `verified`, `tenantId` or `ownerId`. One field, so a change is attributable.
3. **Re-read the object with a fresh session.** The write is not the finding; the read is. A 200 on the update with an
   unchanged object closes the route.

**What closes it:** a response whose object does not carry the extra field, and a re-read that shows the old value. Two
failures look like a close and are not: a route that returns the body it received without persisting it, and a field that
is accepted but ignored on the next request. Both are why the third test is a fresh session rather than the update
response.

### Three binding families: the field, the spelling, and the handler

The three steps above are the control. These families say what to vary inside it. Each one changes a single thing
about the request and reads the object back in a fresh session, because the write response is not the evidence and
the file's own `Tested against` cell for `MA-2` shows what a 200 with a dropped field looks like.

| Id | Family | How to vary the input | What separates the two cases | Shape | Provenance | Source |
| --- | --- | --- | --- | --- | --- | --- |
| MA-F1 | The field list: one field at a time against the form's own body | Record the exact body the front end sends, then add one field per request - a field the object's own read-back exposes and the form does not send (`role`, `points`, `balance`, `verified`, `ownerId`, `tenantId`, `createdAt`), and a field that exists only on the admin or sibling representation of the same resource. One field, so a change is attributable, and the same body otherwise | The fresh-session re-read carries the new value and the field is the finding; the re-read carries the old value and the route is closed for that field. Two failures look like a close and are not: a route that returns the body it received without persisting it, and a field accepted but ignored on the next request. When no representation returns the field at all, the evidence is the side effect rather than the response, and the report says which side effect it measured | The binding is the defect, and the hidden property is the field to look for: [A: S112 "If possible, avoid using functions that automatically bind a client's input into code variables, internal objects, or object properties" captures/s112-owasp-api3-2023-object-property.md] [A: S112 "Fuzzing is usually used to identify additional (hidden) properties. Whether they can be changed is a matter of crafting an API request and analyzing the response. Side-effect analysis may be required if the target property is not returned in the API response." captures/s112-owasp-api3-2023-object-property.md] [A: S112 "The API endpoint allows a user to change, add/or delete the value of a sensitive object's property which the user should not be able to access" captures/s112-owasp-api3-2023-object-property.md] | D | S112 V fetched 2026-12-09 |
| MA-F2 | The spelling and shape the binder matches | Hold the field and change how it is named: camelCase and snake_case, a nested object (`profile: {"role": "admin"}`), a bracket path (`user[role]`), an indexed path (`roles[0]`, `accounts[2].name`), a dotted path, a duplicate key sent twice, the empty string, `null`, and a value of the wrong type. Then read the object back after each one | One spelling writes and another does not, in the same session on the same route, means the binder is doing the matching and the filter is narrower than it looks, and the layer that let it through - framework, controller allowlist or column mapping - is what the report names, because that is what the fix has to change. If every spelling writes, the field is simply writable and the finding is `MA-F1`, not a bypass. If none writes, the allowlist sits at the model or the DTO and the family is closed on that route | [A: S113 "Review which inputs the binding mechanism exposes, including nested objects." captures/s113-owasp-mass-assignment.md] [A: S114 "Constructor binding supports `List`, `Map`, and array arguments either converted from a single string, for example, comma-separated list, or based on indexed keys such as `accounts[2].name` or `account[KEY].name`." captures/s114-spring-modelattribute-binding.md] | D | S113 V fetched 2026-12-09, S114 V fetched 2026-12-09 |
| MA-F3 | The handler: the same object through another route or verb | Keep the body and the spelling and change the handler: create against update, `PATCH` against `PUT`, the bulk or import route, the nested route that updates a parent with its children, the mobile or older API version, the admin console's own JSON endpoint, and the quieter verb on the same path that `MA-3` found by trying them | A field refused on the form's own route and accepted on a sibling handler means the allowlist lives per handler while the model is open, which is the stronger finding because the fix is every handler and not one. A field refused on every handler closes the object for this class. What separates it from `MA-F2`: the name never changes, only the route or the verb, so a difference between two answers is two handlers and not two spellings | The allowlist is per handler, and the fix has to reach every one: [A: S113 "Explicitly allow-list fields when binding to an object with additional properties." captures/s113-owasp-mass-assignment.md] [A: S113 "DTOs and field allowlists restrict writable properties; they do not replace authorization for the requested object and operation." captures/s113-owasp-mass-assignment.md] | D | S113 V fetched 2026-12-09 |

## 2. The requests that worked

| ID | Primitive | Class | Precondition it needs | Shape, where the source gives one | Provenance | Source | Tested against | Result |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| MA-1 | The profile update binds the whole body, so a balance field on the user record is writable | business logic / loyalty | A user record that carries the value as a column, and an update handler that maps the body onto the record without an allowlist | [A: X23 "PUT /api/profile" captures/x23-cafe-club-loyalty.md] with the intended fields plus `points`, and the balance is written. The control is the same call with only the intended fields, which leaves the balance unchanged. A lab, not a live programme | F | X23 O (undated page), X118 O fetched 2026-12-10 | - | - |
| MA-2 | A role field on the same route as the profile, bound by an unfiltered merge | authz / role | A profile route that merges the request body into the user object, and a `role` column the authorization reads | The published call is the profile route itself: [A: X75 "app.patch('/api/v1/user/profile', async (req, res) => {" captures/x75-mass-assignment-role.md] and the defect is one line inside it: [A: X75 "Object.assign(user, req.body); // blindly assigns all user input" captures/x75-mass-assignment-role.md] The body carried `"role": "admin"` and the account became an administrator. The control is the same call with the fields the form sends | F | X75 O (undated page), X101 V 2025-03-14 | mattermost, 2026-12-09: measured negative - `PUT /api/v4/users/{self}/patch` carrying `roles: ["system_admin"]` answered 200, and `GET /api/v4/users/me` after it returned `system_user` | Nothing proved. The route answers 200 and drops the role, so the row closes on this surface with a re-read rather than with the response. The second-method arm (`MA-3`) was not run. |
| MA-3 | The same path answers on a second HTTP method, and the second handler binds more | recon / method surface | A route registered for more than one verb, where the handler for the quieter verb does the merge the main one does not | The discovery step is cheap and it is the one that found `MA-2`: [A: X75 "I tried changing the HTTP method to POST, PUT, and PATCH" captures/x75-mass-assignment-role.md] and the `PATCH` answer differed from the `PUT` one, which is the signal that a second handler exists. The control is the same path on the verb the front end uses | D | X75 O (undated page) | - | - |

## 3. What separated the paid report from the unpaid ones

**The class is common and rarely paid, and the gap is the impact rather than the bug.** `X65` puts it in one line: [A: X65 "88 disclosed reports use this technique, 5 with a public bounty (median $3,000, highest $5,000)." captures/x65-bugbounty-wiki-mass-assignment.md] Five in eighty-eight. A writable field that changes nothing observable is the same code defect as `MA-2` and worth nothing.

**What the paid ones had.** The field changed the principal or the money. `MA-2` is the first: a `role` field that the
authorization reads. `MA-1` is the second: a balance. Both are one re-read away from a report that a triager can
reproduce, and both name the field in the title.

**What the unpaid ones look like.** A writable `nickname`, a `createdAt` that moves, an `emailVerified` on an account
whose email nobody can reach. The class is also a duplicate magnet on any programme that has been open for a year,
because the shallow scan for it is one parameter away from the front end's own body. Read the programme's disclosures for
the route before the write-up, as our record says (`_knowledge/from-finding-to-paid/TRIAGE.md` section 5).

**What the sources do not settle.** Both F rows are undated personal writeups and one is a lab, so the class's public
record in this estate is thin and the aggregate above is the only measure of how it is paid. The file says that rather
than padding the table.

## 4. Reach on a stack we have already mapped (rule 71)

| Where the body is bound | Rows on our stacks that reach it | The first request on a mapped target | What the answer tells you | Tested against |
| --- | --- | --- | --- | --- |
| A cart or order entry | hybris-occ 29 (mass-assign price fields on a cart entry) | The cart add with the price field added to the body, then a cart read | A cart total that carries the client's price is the finding; a total rebuilt from the catalogue closes the field | superdrug, 2026-12-08: Holds. Client-supplied price fields are accepted and ignored on `sv` exactly as on `sd`: 200, no error, no effect on unit price, line price or total. The cross-brand divergence recorded for the quantity field (`sv` answers 200 to `qty=-1` and clamps `999999` to 6, where `sd` refuses both) does not extend to the price fields. `lead: no`. Minutes: 9. (2026-12-08-sv-anonymous-cart-price-fields.md) |
| A user or profile record | wordpress 48 (options and meta written from caller input), and the identity routes behind the clinical rows | The profile update with one extra field, then a re-read from a fresh session | The re-read is the measurement; the update response is not | |
| Any JSON API on a mapped host | the storefront and gateway routes in `hybris-occ` 1 to 5, and the plugin routes in `mattermost` 71 to 78 | The same path on the other verbs, before any body work | A different answer on a second verb is a second handler, and that handler is where `MA-2` was found | superdrug, 2026-12-07: The crossing holds. A token minted with `base_site=sv` is accepted on the `sd` path and returns `sd` product data (request 6). The `base_site` claim a token carries does not constrain the base site a request may name in its path. (2026-12-07-base-site-tenant-crossing.md); superdrug, 2026-12-07: The falsifier fired. The cart's store sub-resource enforces ownership against the email-shaped `userId`, so `G17`'s 200 does not carry from the cart itself to this sub-resource, and the map's reading - reachability, ownership still held - extends here. Primitive row 1 stays as the map has it. H2 closes as a negative. (2026-12-07-cart-stores-email-userid.md); superdrug, 2026-12-07: closed negative, and a stronger one than the guest-token rows. R1 and R2 answer 200 with C's own cart (amount to pay £13.99) and C's own points balances, so the endpoint works and the control is real. R3 and R4 answer 403 `AccessDeniedError`, so the ownership check holds for a signed-in customer naming a second customer's identifier on both money-shaped objects. This is what `G17`'s email-shape 200 does not do: the reachability the map recorded does not become an authorization gap, and it does not become one just because the principal is a real session. (2026-12-07-customer-session-cross-account-reads.md); superdrug, 2026-12-07: the route family is dead on this tenant. Not a validation gap and not an authorization gap - the feature is switched off. The read path and the write path return the same `IllegalStateError`, so there is nothing to validate because the controller refuses before it reaches any validation. The row closes with three refusals recorded: 400 disabled on read, 400 disabled on write, and 403 on a foreign identifier. (2026-12-07-point-share-validation-reads.md); superdrug, 2026-12-07: Negative: cross-principal cart reach refuses at every point - 400 `Cart not found.` when the code is addressed under `current`, 400 `Cart is not anonymous` on the merge, 403 `AccessDeniedError` when the foreign principal is named in the path - with the owner's. (2026-12-07-chain7-cart-cross-principal.md) |

## 5. What this file does not hold

- **No live-programme F row.** The two request shapes are a lab and an undated writeup.
- **No family worked yet.** `MA-F1` to `MA-F3` are method, not measurement: each names what to vary and which
  observation separates the two cases, and no lane has run one, so none carries a `Tested against` or a `Result`.
- **No measured field.** Two of this file's `Tested against` cells are filled, holding five measurements from five
  attempts, as of `aaa310fa` (2026-12-09).

<!-- knowledge-class-axis:begin - generated by scripts/knowledge-class-axis.py from _knowledge/classes/PRIMITIVES.md; do not edit -->
## 6. The class-axis rows for this family

The class axis holds no row for this class yet. Its rows are the file's own, above, and the
missing row is a gap in the axis rather than a pointer this file forgot: it is listed in
`scripts/knowledge-class-axis.py` as unclaimed, so the number of rows nothing reaches is visible.

<!-- knowledge-class-axis:end -->
