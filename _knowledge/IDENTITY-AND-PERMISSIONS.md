# IDENTITY-AND-PERMISSIONS - how to build the S4 map, and what makes it a map instead of a role list

**Why this file exists.** S4 asks "who can reach what, and as whom". A lane that answers with a list of roles has
answered a different question: roles are the app's vocabulary, and authorization bugs live in the gap between a role and
an object. This file is the method for closing that gap on any target, and the controls that keep it honest.

Sources: `BUG-BOUNTY-PLAN-2026-12-11.md` S4, `_knowledge/METHOD.md` S4. A worked identity model for one stack is
`_knowledge/clinical/IDENTITY-MODELS.md`; how to obtain a second identity to test with is
`_knowledge/capabilities/privilege-escalation-test-identity.md`.

## 1. The four columns, and the one that decides

For every object the target owns, the map records **object -> actor -> verb -> the check that is supposed to stop it**:

| column | what goes in it | why it decides |
| --- | --- | --- |
| object | the thing with an owner: an order, a document, a cart, a card, a member record | an object with no owner cannot be broken, so it is not a target |
| actor | the identity that can reach it, by name of the role **and** the capability that role actually holds | two roles with the same capabilities are one actor for testing purposes |
| verb | read, write, delete, share, move - and the route that performs it | a route that mutates is worth more than one that reads |
| the check | `current_user_can`, an ownership filter, a scoped query, a per-object nonce, or **nothing** | "nothing" is the finding; everything else is the control to defeat |

## 2. Two identities, one difference

The only trustworthy test of an authorization decision is two identities that differ in exactly one thing. So S4
produces a pair:

- **A and B**, same role, same tenant, different data. Every object A can reach, ask whether B can reach it with A's
  identifier. This is the IDOR control, and it needs nothing but two accounts.
- **C**, one role higher. Used only for privilege questions, never as the control for an object question, because a
  difference between A and C proves a role boundary, not a missing ownership check.

The vendor role in WC Vendors is the cautionary case: it is a custom role that exceeds Subscriber, so a report that
assumes "low privilege" reads as a design question to a triager unless the impact is stated in what the vendor can
actually do to another vendor's order.

## 3. The check has to be named, or the row is a guess

For each verb, the map says which of these performs the check, and where:

1. **capability** - `current_user_can(...)`, a policy, a middleware guard
2. **ownership** - a query scoped to the caller, `WHERE owner_id = ?`, a permission class
3. **object binding** - a per-object nonce or token bound to the object (`wcv_mark_shipped_<id>` is the correct shape;
   the static `wc_pv_mark_shipped` is the defect)
4. **nothing** - the row that becomes a candidate

A row where the check is "probably the framework" is not mapped. Read the handler.

## 4. What "reachable" means, and the two traps

- **Reachability is a condition, not a default.** WC Vendors' legacy dashboard loads only when the paid Pro plugin is
  active and ships no legacy shim. The file is in the free package; the handler is not reachable on a free install.
  Writing the finding without that condition is how a report gets closed as "not applicable on a default install".
- **Privilege required is part of the finding.** `PR:L` with `I:L` is CVSS 4.3, which many programmes treat as below
  their floor. That is not a reason to leave it out of the map; it is a reason to look for the version of the bug that
  crosses a boundary a triager cares about - a different tenant, another customer's data, a stored-value balance.

## 5. What S4 produces

`programmes/<slug>/PERMISSIONS.md` (or the target's own equivalent), holding: the object list, the actor list with the
capabilities each actually holds, the object -> actor -> verb -> check table, the two identities with how each was
obtained, and a row per candidate that names the missing check. The gate is that a reader can pick any row and say who
can do it, as whom, and what stops them - or that nothing does.
