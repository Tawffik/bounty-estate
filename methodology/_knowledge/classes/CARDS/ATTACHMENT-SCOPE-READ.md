# ATTACHMENT-SCOPE-READ

**Class id:** IDOR-ADMIN sub-shape · **Card written:** 2026-12-11 · **Supersedes:** nothing; this shape had no file

## What the tester does
1. Two identities in one tenant, each with a different scope (department, project, team, organisation unit).
2. Identity A uploads a file to an object in its scope; note the object id, the thread id and the attachment id.
3. Identity B, outside that scope, requests the attachment content route directly, not the object route.
4. Control: the same request for an attachment inside B's own scope, and a fabricated attachment id.
5. Positive: 200 with the bytes. Negative: a denial whose wording is recorded verbatim, because "not found" and "no permission" are different answers.

## Preconditions
Free tenant with at least two users and a scope concept; a file upload; an attachment route that takes ids rather than a session-scoped token.

## Targets tried
| Target | When | What was done | Result | Evidence |
| --- | --- | --- | --- | --- |
| zoho (Desk) | 2026-11-30 | second agent, outside the department, requested thread attachment content | filed, open | `programmes/zoho/PORTAL-READ-2026-12-10.md`; ledger L-17 |
| zoho (CRM) | 2026-11-30 | note attachment read without authorization | filed, open | ledger L-18 |
| mattermost | 2026-12-07 | file read after removal from the team | filed under the parent shape, Not applicable | `programmes/mattermost/reports/finding-4-file-after-removal/DUPECHECK.md` |

## Filed
| Ledger | Programme | What the programme said | Reward |
| --- | --- | --- | --- |
| L-17 | Zoho Desk | Open, bounty Pending, acknowledged 1 December | pending, $200 tier |
| L-18 | Zoho CRM | Open, bounty Pending, acknowledged 2 December | pending, $200 tier |

## Does a programme pay for this class
Zoho publishes tiers: Medium $200 (`bugbounty.zohocorp.com/bb/info`, read 2026-12-11 04:41 EET) and both open rows sit at
CVSS 6.5 Medium. No other programme has answered this shape with anything but Not applicable.

## What would make it pay
An answer from Zoho. Nothing about the technique changes: the four open rows are the test.
