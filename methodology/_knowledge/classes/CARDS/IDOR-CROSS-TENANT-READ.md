# IDOR-CROSS-TENANT-READ

**Class id:** IDOR-ADMIN · **Card written:** 2026-12-11 · **Supersedes:** `_knowledge/classes/knowledge/IDOR-ADMIN.md` and `state/IDOR-ADMIN.md`

## What the tester does
1. Create two identities in the same product, one with a role that should not reach the other's object.
2. Enumerate or derive the object id the second identity owns (uuid, numeric, or a slug).
3. From the low-privilege session, request that object on the same route the owner uses.
4. Pair every request with a control: the same route for an object the low-privilege identity does own, and a fabricated id.
5. Record status, body shape and the field that differs. A 200 with an empty body is not a pass.

## Preconditions
Two accounts, one tenant or two tenants of the same product, created for free; a populated object owned by the second
identity; the route reachable by the low-privilege role in the UI at all.

## Targets tried
| Target | When | What was done | Result | Evidence |
| --- | --- | --- | --- | --- |
| superdrug | 2026-12-07 | base-site tenant crossing with a token minted for one store used on the other's path | crossing holds | `programmes/superdrug/attempts/2026-12-07-base-site-tenant-crossing.md` (LOOKUP.md row) |
| superdrug | 2026-12-07 | cart sub-resource ownership against the user id | falsifier fired: ownership enforced | `programmes/superdrug/attempts/2026-12-07-cart-stores-email-userid.md` |
| aiven, mattermost, okx, shopify, temu, wordpress-plugins | to 2026-12-10 | 12 further attempts, summarised in the generated lookup | mixed, each recorded on its own attempt file | `_knowledge/classes/LOOKUP.md`, IDOR-ADMIN row |

## Filed
| Ledger | Programme | What the programme said | Reward |
| --- | --- | --- | --- |
| L-07, L-08, L-09 | OKG (HackerOne) | Duplicate, three for three | $0 |
| L-01, L-02 | Mattermost (Bugcrowd) | Not applicable, one duplicate | $0 |
| L-15, L-16 | Zoho | Not an Issue, bounty not eligible | $0 |
| L-17 to L-20 | Zoho | Open, bounty Pending (not closed) | pending |

## Does a programme pay for this class
Conditionally. Shopify pays only for escalation to Sensitive Permissions, direct financial impact, or Buyer PII it
names, and states that a staff member with orders permission reading basic buyer information is invalid
(`bugbounty.shopify.com/policy.md`, read 2026-12-11 06:39 EET). Shopify also publishes the endpoints it will not accept:
`/admin/shop.json`, `/admin/settings/general.json`, `/admin/users.json` (same page). A generic cross-identity read is
the class that produced 0 of 26 paid rows.

## What would make it pay
The object must carry data a policy names, the identity must be the one the policy names, and the boundary must be one
the policy lists as paid. Otherwise it is a duplicate or a by-design answer.
