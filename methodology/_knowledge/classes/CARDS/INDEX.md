# Class cards - one file per vulnerability class

A card is one thing a tester does, reusable across targets. It carries the technique, the preconditions, every target
where it has been tried with the result on that target, and the exact evidence path. A card is not a finding and not a
target file: if two programmes share the technique, they share the card and differ only in the "Targets tried" table.

Built 2026-12-11 from what already exists: `_knowledge/classes/LOOKUP.md` (generated, 40 classes), the class files under
`_knowledge/classes/knowledge/` and `state/`, `submissions/LEDGER.md` (26 rows) and the 19 `DUPECHECK.md` files in the
programmes tree. No card carries a target or a result that is not in one of those files.

**The estate's own count, from the generated LOOKUP footer:** 40 classes, 15 with a class file, 25 the axis holds with
no file, and 46 attempts the return run could not bind to any row. The 25 without a file are where the drift is: an
attempt lands, nobody files it under a class, and the next lane re-runs it. This folder closes that by giving every
class that has been tried one file, and by naming the 25 that have not been tried as deliberately empty.

| Card | Class id | Targets tried | Filed |
| --- | --- | --- | --- |
| `IDOR-CROSS-TENANT-READ.md` | IDOR-ADMIN | aiven, mattermost, okx, shopify, superdrug, temu, wordpress-plugins | 8 rows |
| `ATTACHMENT-SCOPE-READ.md` | IDOR-ADMIN (sub-shape) | zoho, mattermost | 2 rows |
| `PARENT-ID-IGNORED-WRITE.md` | AUTHZ-VERTICAL-ROLE (route shape) | zoho | 2 rows |
| `PERMISSION-MODEL-ESCALATION.md` | AUTHZ-VERTICAL-ROLE | shopify | 0 rows |
| `ANON-READ.md` | ANON-READ | superdrug | 0 rows |
| `SECRET-IN-CLIENT-BUNDLE.md` | ANON-READ (sub-shape) | aiven, superdrug | 1 row |
| `WEBHOOK-CREDENTIAL-READ.md` | IDOR-ADMIN (credential shape) | mattermost | 1 row |
| `INCOMPLETE-FIX.md` | INCOMPLETE-FIX | mattermost | 0 rows |
| `BUSINESS-LOGIC-STATE.md` | BUSINESS-LOGIC | okx, superdrug, wordpress-plugins | 5 rows |
| `STORED-XSS.md` | XSS | superdrug, wordpress-plugins | 0 rows |

Ten cards cover the classes of 23 of the 26 ledger rows. The three that sit on no card are the OKG
signature-verification rows (L-07 to L-09), a crypto class with no card yet. Seventeen of the 26 have a programme reply
and are indexed in `submissions/CLOSED.md`; the four open Zoho reports and the three rows with no answer are not closed.
