# ANON-READ

**Class id:** ANON-READ · **Card written:** 2026-12-11 · **Supersedes:** `_knowledge/classes/knowledge/ANON-READ.md`, `state/ANON-READ.md`

## What the tester does
1. Map the routes the front end calls, then request them with no session.
2. Batch them with a control path that cannot exist, so a catch-all response is distinguishable from a real one.
3. Record the status, the body shape and whether the response differs from the control.

## Preconditions
None beyond a reachable host; this is the cheapest class in the estate and the most saturated.

## Targets tried
| Target | When | What was done | Result | Evidence |
| --- | --- | --- | --- | --- |
| superdrug | 2026-12-07 | 66 anonymous GET requests over 65 distinct paths, four batches, no token | no hit recorded | `programmes/superdrug/attempts/2026-12-07-anonymous-get-sweep.md` |
| superdrug | 2026-12-10 | review collection DTO, owner identifier | NEGATIVE, clean | `programmes/superdrug/attempts/2026-12-10-42-review-dto-owner-identifier.md` |

## Filed
| Ledger | Programme | What the programme said | Reward |
| --- | --- | --- | --- |
| L-04, L-05 | Superdrug (Intigriti) | closed out of scope, verdict unread behind the Intigriti login | $0 |

## Does a programme pay for this class
Rarely for what an anonymous sweep finds. Superdrug's two answers were out of scope and the programme has since answered
the same surface as "by design" (L-06).

## What would make it pay
Data a policy names, not a route that answers. Two of the three ledger rows on this card were out of scope on the asset,
not on the technique.
