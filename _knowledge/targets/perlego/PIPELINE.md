# PIPELINE.md - perlego

**Stage: S0 done.** Set by the knowledge-base lane on 2026-12-10 from `programmes/perlego/STATE.md`, checked
against `_knowledge/METHOD.md`. The stages below are the base's stages; this file carries only what is
perlego's, so an edit to the base reaches this target and an edit here cannot fork the method.
**Programme folder:** `programmes/perlego/`. **Type:** W2 (`programmes/SHORTLIST.md`).
**Ledger source:** `programmes/perlego/LEDGER.json`.

Nothing has been run on this target. No account, no request, no evidence, nothing sent. The route is email only: no
platform, no card, no filing.

## 1. Stage state

| Stage | State | The number that proves it | Where it is written |
| --- | --- | --- | --- |
| S0 Authorisation | **done 2026-12-10** | the policy read in full from `https://security.perlego.com/VRP.pdf` (371 lines, `pdftotext -layout`), covering `*.perlego.com` and `*.perlego.ai`; the out-of-scope list quoted; no safe harbour and an explicit reservation of legal action | `programmes/perlego/STATE.md` sections 1-3 |
| S1 Duplicate floor | **partial** | no disclosed corpus and no public write-up; an Open Bug Bounty listing handles XSS, open redirect, CSRF and improper access control, so those four classes are assumed swept | `programmes/perlego/STATE.md` sections 8 and 9 |
| S2 to S6 | not done | 0 of 39 cells terminal (0.0%), read from `_knowledge/LANES.md` on 2026-12-10 | `programmes/perlego/LEDGER.json` |

## 2. What is dark

- No testing account, so no request has been made and nothing has been measured.
- The first attempt is designed and not run: authenticated object access across two accounts we own on one
  Perlego-owned API route, with the control, the measurement and the stop rule written before the request
  (`programmes/perlego/STATE.md` section 9).
- Two questions belong to the owner: whether a dedicated testing account may be self-registered and a second paired
  with it; and whether he accepts a programme with no safe harbour, an explicit legal-action clause, and a ceiling of
  $1,000 for everything short of a critical server-side bug.
- A credential finding cannot be validated on this programme: the policy says to report it and not to test whether it
  works, which makes a credential find a report rather than an attempt.

## 3. Next action

The owner's word on the two accounts and on the no-safe-harbour trade. Nothing is requested until he answers.

## 4. Where a cold lane starts

1. `programmes/perlego/STATE.md` - the record, written 2026-12-10, with every quote taken from the PDF extraction.
2. `_knowledge/targets/perlego/PROFILE.json` - the profile the generator emits the plan set from.
3. `programmes/perlego/STATE.md` section 11, the family index.
