---
name: mass-assignment
description: Use when a request that legitimately writes one field is handled by code that binds every field it receives - a profile update, a registration, an address or an order edit - and the question is which fields the server decided rather than the client.
triggers: [mass assignment, autobinding, bind, fillable, guarded, permit, strong parameters, role, is_admin, owner_id, tenant_id, CWE-915]
class: [axis gap: API and mobile; CWE-915 nearest]
owner: AT-06 class knowledge
used-by: api, web-front
feeds: [playbooks/api-versioning.md, playbooks/bfla-authz.md, playbooks/idor-object-level.md, playbooks/wordpress-authz.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/api-contract-first.md]
---

# mass-assignment

Every write endpoint has a set of fields it means to accept. Where the framework binds the request body to the object, the
set is decided by whoever wrote the allow-list, and where nobody did, it is decided by the client. The class is that
question: which fields did the server choose, and which ones did the request choose.

## WHEN TO USE

- A profile, account, registration, address, order or listing edit that takes a body of named fields.
- A framework with an autobinding convention: Rails `permit`, Laravel `$fillable`/`$guarded`, Spring `@ModelAttribute`,
  Django `ModelForm`, ORMs that hydrate an entity from a request map.
- A response that shows the object's fields back to you, which is how you learn the column names worth trying.
- A write endpoint where a field name and a value arrive as a pair, which is the column-name variant.

## THE PRIMITIVE

The client sends a map. The server turns the map into an object. Between those two sentences there is a decision: the
allow-list. Four shapes decide the class, and they get progressively cheaper to find:

- **no allow-list at all**: the map is bound whole (`permit!`, `$request->all()`, a generic setter loop);
- **an allow-list on create and not on update**, which is the commonest, because the create path was written first and
  reviewed once;
- **an allow-list that contains a field the client must never set**: `role`, `is_admin`, `owner_id`, `tenant_id`, `price`,
  `status`, `verified`, `balance`, `created_at`;
- **the client supplies the column name**, so the allow-list question becomes a write to whatever column the request names.

The last one is the strongest and the least often tried. Where an endpoint takes `field` and `value`, the primitive is not
"extra attribute accepted" but "arbitrary column written", and no amount of allow-listing the attributes helps.

## THE REAL CASE

**GHSA-x8jf-9g87-j232, TeamPass 3.2.0.5**: "Any authenticated, non-read-only TeamPass user can escalate their own account
to full administrator (or rewrite any column of any user record) with a single HTTP request. The `save_user_change` action
in the user-profile AJAX handler writes an attacker-controlled column name into an `UPDATE` statement against the users
table, with no allow-list of writable fields. Because the action is explicitly exempted from the manager/admin
authorization block, both a standard user (targeting themselves) and a manager (targeting anyone, including the built-in
admin) can set privileged flags such as `admin`, `gestionnaire`, `can_manage_all_users`, or overwrite the `pw` password
hash." CVSS 8.8, CWE-915 with CWE-269 and CWE-639. Read at
https://github.com/nilsteampassnet/TeamPass/security/advisories/GHSA-x8jf-9g87-j232

That record is the class at its root: the column name is the payload, and the write is against the users table, so the
field list a lane would enumerate from the response is not the boundary at all.

**CVE-2025-2304, Camaleon CMS**: "A Privilege Escalation through a Mass Assignment exists in Camaleon CMS. When a user
wishes to change his password, the `updated_ajax` method of the UsersController is called. The vulnerability stems from the
use of the dangerous `permit!` method, which allows all parameters to pass through without any filtering." CVSS 9.4, CNA
Tenable. Read at https://cveawg.mitre.org/api/cve/CVE-2025-2304 with Tenable's research advisory at
https://www.tenable.com/security/research/tra-2025-09

The lesson in the pair: the vulnerable endpoint in Camaleon is a **password change**, which is the last place anyone looks
for a role field. The endpoint's stated purpose tells you nothing about the field set it binds.

## THE TEST

1. Read the field set before sending anything. Take the write endpoint's contract, the form fields in the bundle, and the
   object's own representation from a read you are allowed to make, and write down every field the client can see. Then
   mark the ones the client must not set: the role and permission flags, the owner and tenant identifiers, the price, the
   status, the verified flag, the balance.
2. Baseline: update one field you are allowed to update, on an object you own, and read the object back from the server's
   own representation. That pair is the control for every arm below.
3. Additive arm: the same request with one privileged field added and set to a value whose landing is visible (`role=admin`,
   `is_admin=1`, `owner_id=<another account you own>`, `balance=100000`). The read-out is the object's state or the effect
   of the new value, never the response body.
4. Replacement arm: send only the privileged field, so the request is not a valid update of the intended one. A `200` that
   writes it is the same finding with fewer excuses to explain it away.
5. Column-name arm, the TeamPass shape: where the endpoint takes a field name and a value, send the name of a column the
   endpoint never mentions, and read that column back through a read you are allowed. A write there is the class.
6. Nesting arm: put the privileged field where the allow-list does not look, inside a nested object or an array element
   (`user[role]`, `items[0][price]`, `$set`), and read the object back.
7. Stop at one field written that the client should not have set, read back from the server's own representation of the
   object, with the effect named.

**Artifact the attempt carries.** The request with the added field, the object's state read back showing the field landed
or the effect it produced, and the baseline update beside it.

**Stop condition.** One field, on an object you own. Never escalate a real account's role, never write a column on a record
that belongs to someone else, and where the only reachable object is another user's, write the finding from the contract
and the response and record the arm as unmeasured with the blocker named.

## THE CONTROL

- **The baseline update on the same object.** The allowed field changes and is read back. That is what a working write
  looks like.
- **The same request with the privileged field set to its current value.** Accepted or refused, it tells you whether the
  field is bound at all before it tells you whether the change matters.
- **A `422` or `403` naming the field.** The allow-list working, and the common answer.
- **The object's state after a legitimate change**, read through the same representation, so the read-out is trusted before
  the arm that matters.
- **The absent-field control.** Send the update with the privileged field absent. If the field is absent, the object's value
  unchanged, and the field added all behave the same way, the field is not being read and nothing has been measured.

## FALSE POSITIVES

- **A field echoed in the response and not persisted.** Read the object, not the echo.
- **A field accepted because the caller is an administrator.** That is the feature.
- **A `role` or `status` field that is a display label or a workflow note.** Read what the value does before calling it
  privilege.
- **An unknown field silently ignored.** That is the allow-list working, and it is the answer most endpoints give.
- **A `200` with no state change.** Compare the object before and after.
- **A nested field rejected by a schema that validates the top level only in appearance.** Check the rejection's message;
  if it names the nested field, the schema is doing the work.
- **A change confirmed only by the response's own copy of the object.** A server that echoes what it received will show
  your field whether or not it stored it.

## WHAT IT PAYS

Vertical privilege escalation from an ordinary account, which is the finding most programmes accept without a chain, and on
a multi-tenant product a `tenant_id` or `owner_id` write is a cross-tenant write. The column-name variant pays at the top
of the range because it reaches the password hash and the permission flags in one request, which is what TeamPass scores at
8.8 with a single authenticated user as the only precondition.

## BENCHMARK

Accepted:

- The request with the field, the object's state read back, and the effect named.
- The baseline update on the same object as the control.
- The field list the server actually binds, taken from a read rather than guessed.
- For the column-name shape, the column written and the read that shows it.

Rejected:

- The response body as the evidence that the field was stored.
- A role change that no action of the new role has confirmed.
- A field that is admin-writable by design.
- An unknown field ignored, filed as a finding.
- A write on a record that is not yours, in any environment.

## SOURCES

- [S1] https://github.com/nilsteampassnet/TeamPass/security/advisories/GHSA-x8jf-9g87-j232 - TeamPass 3.2.0.5,
  `save_user_change` writes an attacker-controlled column name into an `UPDATE` with no allow-list; CWE-915, CVSS 8.8.
  Step 5 and the artifact line.
- [S2] https://cveawg.mitre.org/api/cve/CVE-2025-2304 and https://www.tenable.com/security/research/tra-2025-09 - Camaleon
  CMS privilege escalation through `permit!` in a password-change action; CVSS 9.4, CNA Tenable. THE REAL CASE's second
  record and the reason step 1 lists fields from the object rather than from the endpoint's purpose.
- [S3] https://cheatsheetseries.owasp.org/cheatsheets/Mass_Assignment_Cheat_Sheet.html - the allow-list conventions per
  framework, which is what step 1's field list is built from.
- [I] Estate: the OCC customer and address write routes under `/occ/v2/{baseSiteId}/users/...` are mapped in
  `_knowledge/hybris-occ/`, and the read-side projection selector (`fields=`) is the sibling question owned by
  `playbooks/occ-property-exposure.md`. The write-side field-set diff was not measured as of 2026-12-10; the first request
  is step 1's list against a `PUT` on an account we own, and until it is sent this class is unmeasured on this estate.
