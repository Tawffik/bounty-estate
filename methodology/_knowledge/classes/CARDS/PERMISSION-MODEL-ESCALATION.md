# PERMISSION-MODEL-ESCALATION

**Class id:** AUTHZ-VERTICAL-ROLE · **Card written:** 2026-12-11 · **Supersedes:** nothing; this shape had no file

## What the tester does
1. A staff or app identity with a known, narrow permission set.
2. List the actions the product's own documentation says are gated behind the sensitive permissions.
3. Attempt one action from each sensitive group through the UI and through the API, in the same session.
4. Record both surfaces for every attempt. The finding is only the difference between them; a denial on both is a measured negative and is written down as one.
5. Never use a read of an endpoint the policy lists as public: on Shopify those are `/admin/shop.json`, `/admin/settings/general.json` and `/admin/users.json`.

## Preconditions
A tenant where a staff member can be created with a permission set that excludes the sensitive groups; the product publishes which groups are sensitive; both surfaces reachable with the same session.

## Targets tried
| Target | When | What was done | Result | Evidence |
| --- | --- | --- | --- | --- |
| shopify, dev store `0xtefa-h1-test` | 2026-12-11 06:36-06:38 EET | zero-permission staff identity against Manage Settings, Manage Payment Settings and Themes, UI and JSON paths | UI denied settings and payments ("You need permission to view this feature"); themes rendered no content and no denial; `themes.json` 403; `shop.json` 200 and on the programme's N/A list | this card; `programmes/shopify/STATE.md` section 3 |

## Filed
None. The shape has never been filed.

## Does a programme pay for this class
Yes, and it publishes the price: "Permissions - $500-$1,000 ... Escalation to one of our Sensitive Permissions (Manage
Settings, Manage Payment Settings and Themes) ... Reward: $500 bounty, Triage, for staff" (`bugbounty.shopify.com/policy.md`,
read 2026-12-11 06:39 EET). GitLab pays $500 (medium) and $1,000 (critical or high) at triage (`hackerone.com/gitlab`,
read 2026-12-11 04:40 EET).

## What would make it pay
An action from a sensitive group that succeeds for an identity without that permission, on the API, where the UI
refuses the same action in the same session. The object has to exist first: create it as the owner, then attempt it as
the staff identity.
