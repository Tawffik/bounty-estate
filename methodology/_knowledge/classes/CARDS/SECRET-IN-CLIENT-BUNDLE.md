# SECRET-IN-CLIENT-BUNDLE

**Class id:** ANON-READ sub-shape · **Card written:** 2026-12-11 · **Supersedes:** nothing; this shape had no file

## What the tester does
1. Fetch the shipped JS bundles from a public page.
2. Search for credential shapes: `client_secret`, bearer strings, `phc_`, long hex, key names in config objects.
3. For each hit, decide what the credential can do before touching it, and record that decision instead of testing it.

## Preconditions
A public SPA; a credential that ships to the browser.

## Targets tried
| Target | When | What was done | Result | Evidence |
| --- | --- | --- | --- | --- |
| aiven | 2026-11-23 to 2026-12-09 | OAuth client secret for the admin API found in the SPA bundle, recorded and never used | unmeasured by instruction; rotation owed to Aiven | `programmes/aiven/recon/REDACTED.md`; `REDACTION-MANIFEST.md` row 3 |
| superdrug | 2026-11-11 | NHS production and integration API keys in the Video GP frontend bundle | filed, closed out of scope | ledger L-05 |

## Filed
| Ledger | Programme | What the programme said | Reward |
| --- | --- | --- | --- |
| L-05 | Superdrug (Intigriti) | closed out of scope, verdict unread | $0 |

## Does a programme pay for this class
Sometimes, and it depends on the credential's power, not on its presence. A client id and a public project key pay
nothing; a secret that mints admin tokens pays if the programme treats its own bundle as in scope.

## What would make it pay
A credential that reaches a sensitive action, with the reach demonstrated without using it destructively, and a
programme whose scope covers the surface the bundle came from.
