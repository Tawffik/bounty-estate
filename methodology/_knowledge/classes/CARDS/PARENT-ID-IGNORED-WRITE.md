# PARENT-ID-IGNORED-WRITE

**Class id:** AUTHZ-VERTICAL-ROLE (route shape) · **Card written:** 2026-12-11 · **Supersedes:** nothing; this shape had no file

## What the tester does
1. Two identities, each owning a parent object (project, list, board) with a child (task, card, note).
2. Identity A notes its own parent id and child id, and one child id owned by B.
3. Send a write or delete to A's parent path carrying B's child id: `DELETE /api/v1/projects/{A}/tasks/{B-task}`.
4. Control: the same call with A's own child id, and the same call with a fabricated child id.
5. Positive: the action succeeds on B's child. The claim is that the server validates the session's right to the parent path and never checks the child's parent.

## Preconditions
Any product with nested resources and a delete or update route that carries both ids.

## Targets tried
| Target | When | What was done | Result | Evidence |
| --- | --- | --- | --- | --- |
| zoho (Invoice) | 2026-11-30 | task delete with another project's task id | filed, Not an Issue | ledger L-15 |
| zoho (Books) | 2026-11-30 | same route, same shape | filed, Not an Issue | ledger L-16 |

## Filed
| Ledger | Programme | What the programme said | Reward |
| --- | --- | --- | --- |
| L-15 | Zoho Invoice | Not an Issue, bounty not eligible | $0 |
| L-16 | Zoho Books | Not an Issue, bounty not eligible | $0 |

## Does a programme pay for this class
Zoho answered twice that it does not, on two products, for this shape. No other programme has been asked.

## What would make it pay
Evidence of impact beyond the object: data destruction at scale, a cross-tenant effect, or a financial consequence. A
task deleted inside one product's own tenant did not clear the bar twice, so a third product on the same route is not
worth a filing without that extra step.
