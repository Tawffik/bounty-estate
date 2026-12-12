# WEBHOOK-CREDENTIAL-READ

**Class id:** IDOR-ADMIN (credential shape) · **Card written:** 2026-12-11 · **Supersedes:** nothing; this shape had no file

## What the tester does
1. A member with no role on an object asks for that object by id.
2. Compare the by-id response with the list response in the same session: the difference is the claim.
3. A credential field (webhook URL, token, signing secret) in the by-id response is the whole finding, because possession is authorization.

## Preconditions
A product where the list endpoint strips a credential field and the by-id endpoint does not.

## Targets tried
| Target | When | What was done | Result | Evidence |
| --- | --- | --- | --- | --- |
| mattermost (Playbooks plugin) | 2026-12-05 | team member with no playbook role read the by-id playbook and received the incoming webhook URL | filed, Not applicable | `programmes/mattermost/findings/MM-1-webhook-url-from-public-playbook/REPORT.md` |

## Filed
| Ledger | Programme | What the programme said | Reward |
| --- | --- | --- | --- |
| L-01 | Mattermost (Bugcrowd) | Not applicable, $0: the URL is retrievable because the playbook is public, and making it private is the programme's own mitigation | $0 |

## Does a programme pay for this class
Not on this programme, and the answer named the reason: the object's own visibility made the credential retrievable by
design. The lesson is the precondition, not the technique.

## What would make it pay
A playbook or object that is private, a member who is not in it, and the same by-id read returning the credential. The
public-object variant is closed by the programme's own words.
