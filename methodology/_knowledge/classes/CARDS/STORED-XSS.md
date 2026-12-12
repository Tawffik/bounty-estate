# STORED-XSS

**Class id:** XSS · **Card written:** 2026-12-11 · **Supersedes:** `_knowledge/classes/knowledge/XSS.md`, `state/XSS.md`

## What the tester does
1. Find a field that persists and renders to another identity.
2. Store the smallest payload that proves execution in the second identity's session, not a payload that proves storage.
3. Record the two sessions, the field, and the rendered context.

## Preconditions
A write surface a low-privilege identity can reach; a render surface a higher-privilege identity opens.

## Targets tried
| Target | When | What was done | Result | Evidence |
| --- | --- | --- | --- | --- |
| wordpress-plugins (Unlimited Elements) | to 2026-12-09 | stored XSS candidate, dupe check written | not filed | `programmes/wordpress-plugins/findings/unlimited-elements-stored-xss/DUPECHECK.md` |
| superdrug | to 2026-12-10 | no attempt file binds to this class | none | `_knowledge/classes/LOOKUP.md`, XSS row |

## Filed
None.

## Does a programme pay for this class
WordPress plugin programmes pay, and Patchstack's rules rejected five of ours on other classes, so the rule set has to
be read before the payload is written. Shopify excludes storefront XSS on the staff member's own store
(`bugbounty.shopify.com/policy.md`, read 2026-12-11 06:39 EET).

## What would make it pay
Execution in the higher-privileged session, with the field, the context and both sessions recorded.
