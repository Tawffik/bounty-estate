# INCOMPLETE-FIX

**Class id:** INCOMPLETE-FIX · **Card written:** 2026-12-11 · **Supersedes:** `_knowledge/classes/knowledge/INCOMPLETE-FIX.md`, `state/INCOMPLETE-FIX.md`

## What the tester does
1. Take a published advisory, CVE or merged fix for the product.
2. Read the fix commit, list the paths and fields it covers, and list the ones it does not.
3. Test the uncovered sibling: the same class on the endpoint the patch forgot.
4. A positive is the class still working after the fix, on the route the patch does not touch.

## Preconditions
A published fix with a readable diff; the version in scope; the uncovered sibling reachable.

## Targets tried
| Target | When | What was done | Result | Evidence |
| --- | --- | --- | --- | --- |
| mattermost | 2026-12-07 | admin-only edit bypass after the patch | not filed | `programmes/mattermost/reports/finding-5-patch-bypasses-admin-only-edit/DUPECHECK.md` |

## Filed
None.

## Does a programme pay for this class
Often yes, because a bypass of their own fix is unambiguous and cannot be answered "by design". It also carries the
highest duplicate risk, since the fix is public and someone else may have read it first.

## What would make it pay
The uncovered sibling proven live, with the advisory quoted and the fix commit cited, and a dupe check that read the
advisory's own references rather than searching for the product name.
