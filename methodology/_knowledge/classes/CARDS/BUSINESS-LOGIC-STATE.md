# BUSINESS-LOGIC-STATE

**Class id:** BUSINESS-LOGIC · **Card written:** 2026-12-11 · **Supersedes:** `_knowledge/classes/knowledge/BUSINESS-LOGIC.md`, `state/BUSINESS-LOGIC.md`

## What the tester does
1. Walk a state machine that moves money or entitlement: order created, order paid, order fulfilled.
2. At each step, try the next transition without the condition the product expects (payment, stock, authorization).
3. Record the state before and after, and the value that moved.

## Preconditions
A checkout or payment flow on a free account; the ability to create the object without paying.

## Targets tried
| Target | When | What was done | Result | Evidence |
| --- | --- | --- | --- | --- |
| okx, superdrug, wordpress-plugins | 2026-12-08 | 9 attempts summarised in the generated lookup, including a gift-option probe and an account-host class pass | negatives and unmeasured, each on its own file | `_knowledge/classes/LOOKUP.md`, BUSINESS-LOGIC row |

## Filed
| Ledger | Programme | What the programme said | Reward |
| --- | --- | --- | --- |
| L-11 to L-14 | Patchstack (WooCommerce plugins) | rejected on the programme's own rules, 3.9 four times | $0 |
| L-06 | Superdrug (Intigriti) | Informative: intended functionality by design | $0 |

## Does a programme pay for this class
Sometimes, and never through Patchstack's rules for the shapes we produced. Five filings on this class produced five
rejections, all on rules rather than on proof.

## What would make it pay
A transition that moves money the programme can see, on a product whose policy prices it, with the rule set read first.
