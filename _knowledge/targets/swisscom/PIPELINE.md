# PIPELINE.md - swisscom

**Stage: S0 done, S1 partial.** Set by the knowledge-base lane on 2026-12-10 from `programmes/swisscom/STATE.md`, checked
against `_knowledge/METHOD.md`. The stages below are the base's stages; this file carries only what is
swisscom's, so an edit to the base reaches this target and an edit here cannot fork the method.
**Programme folder:** `programmes/swisscom/`. **Type:** W2 (`programmes/SHORTLIST.md`).
**Ledger source:** `programmes/swisscom/LEDGER.json`.

Nothing has been run on this target. No account, no request, no evidence, nothing sent. This file exists so a lane
starting cold reaches the record from the target name instead of re-reading the programme's repository.

## 1. Stage state

| Stage | State | The number that proves it | Where it is written |
| --- | --- | --- | --- |
| S0 Authorisation | **done 2026-12-10** | 133 in-scope entries and 79 out-of-scope entries, read from the programme's own `scope/inscope.txt` and `scope/outofscope.txt` at commit `77451eb`; 6 brands appear in both lists, so out-of-scope beats in-scope on those; 19 legal entities | `programmes/swisscom/STATE.md` sections 0-3; `programmes/swisscom/SCOPE.md` |
| S1 Duplicate floor | **partial** | the programme's dated exclusion table closes twelve classes by name (leaked credentials, dangling DNS without PoC, harmless XSS, active debug code, NTLM over HTTP among them); no disclosed corpus exists | `programmes/swisscom/STATE.md` sections 4.1 and 9 |
| S2 to S6 | not done | 0 of 1,729 cells terminal (0.0%), read from `_knowledge/LANES.md` on 2026-12-10 | `programmes/swisscom/LEDGER.json` |

## 2. What is dark

- No account on `portal.bugbounty.swisscom.ch`, so no request has been made and nothing has been measured.
- The first attempt is designed and not run: cross-tenant object access on one Localsearch service, with the control
  and the measurement written before the request (`programmes/swisscom/STATE.md` section 10).
- Four questions belong to the owner and block the first request: registration needs a passport or ID with a
  machine-readable zone and bank details in his own name; the portal forbids duplicate accounts, so a second tenant or
  role has to be decided; CHF 100 to CHF 10,000 paid by CHF transfer may not survive the transfer cost; and safe
  harbour lapses if any rule is missed, including the User-Agent indicator.

## 3. Next action

The owner's word on registration and on how a second tenant or role is obtained. Nothing is requested, no account is
created and no filing is prepared until he answers.

## 4. Where a cold lane starts

1. `programmes/swisscom/STATE.md` - the record, written 2026-12-10, every fact dated and sourced.
2. `programmes/swisscom/SCOPE.md` - the 133 entries as rows, with the legal entity that declares each one.
3. `_knowledge/targets/swisscom/PROFILE.json` - the profile the generator emits SCOPE, PLAN, TARGET-MODEL and
   CLASS-FIT from.
4. `programmes/swisscom/STATE.md` section 12, the family index: one row per source, so nothing here has to be
   re-derived from the live pages.
