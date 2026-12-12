# PIPELINE.md - okx

**Stage: S1 - duplicate floor.** Set by the okx lane on 2026-12-07, checked against `_knowledge/METHOD.md`.
**Programme folder:** `programmes/okx/`. **Type:** W4 (`_shared/METHOD-LAYER.md` section 2; the four S0 answers are in
`programmes/okx/scope.md` section 8).
**Ledger source:** `programmes/okx/LEDGER.json`, compiled 2026-12-07T13:34:41+00:00 - **stale as of this file**: it was
compiled before `scope.md` existed and still carries the one placeholder asset. It needs a recompile by the lane that
owns `scripts/zt_gate.py` before its coverage row means anything.

S0 is done and its record is `programmes/okx/scope.md` (written 2026-12-07). S1 is open because one candidate of the two
on disk has a `DUPECHECK.md` and the other, the one this lane intends to work next, does not.

## 1. Stage state

| Stage | State | The number that proves it | Where it is written |
| --- | --- | --- | --- |
| S0 Authorisation | **done** | two quote blocks with the date read (2026-12-07: the in-scope table and the full Out of Scope list); in-scope assets: 10; out-of-scope assets: 7; wildcard or named list: `named list`; type: W4; abandon numbers copied | `programmes/okx/scope.md` |
| S1 Duplicate floor | **partial** | candidates with a DUPECHECK: 1 of 2. `ton-verifysignproof` screened 2026-12-07, verdict KNOWN-OPEN, dead. `aptos-v2-feepayer-verifier` not screened | `programmes/okx/findings/*/DUPECHECK.md` |
| S2 Estate recon | not done | for W4 the "domain" is the package and the band: the module census under `coins/` is not written | `recon/`, a census file to be written |
| S3 Endpoint inventory | not done | for W4 the inventory is the package's exported surface; no count exists | to be written |
| S4 Identity map | not done | for W4 the identities are the roles and keys a module assumes; no count exists | to be written |
| S5 Sweep | not done | 0 cells | `LEDGER.json` (needs the recompile above) |
| S6 Chains | not done | 0 candidates with a chain file; 0 filed | `findings/*/` |

## 2. What is enumerated, with counts

| What | Count | Read from |
| --- | --- | --- |
| in-scope assets | 10 | `scope.md` section 2 |
| out-of-scope assets | 7 | `scope.md` section 3 |
| assets this lane works | 1 (`github.com/okx/go-wallet-sdk`) | `scope.md` section 2 |
| chain modules under `coins/` | not counted | the census is S2 and it is not written |
| candidates on disk | 2 | `recon/WEB3_FINDINGS_STATUS.md`, this file |
| candidates with a DUPECHECK | 1 | `findings/ton-verifysignproof/DUPECHECK.md` |
| candidates dead on the duplicate floor | 1 | same file |
| recon sheets imported | 37 | `programmes/okx/STATE.md` section 1 |

## 3. What is dark

| What is dark | Why it is dark | What would close it | Tool or decision it needs |
| --- | --- | --- | --- |
| The module census | S2 for W4 is the census of packages in the band; it has never been written for this SDK | one file listing every `coins/<chain>` module with its version and its public verifier and signer entry points | a lane, an hour, GitHub code read |
| The Aptos fee-payer candidate's duplicate floor | S1 has not been run on it | `findings/aptos-v2-feepayer-verifier/DUPECHECK.md` with sources a to g and dates | the okx lane, next |
| Whether any live consumer uses a nil `VerifySignProof` as ownership | the TON candidate died without it, and the same question decides the Aptos one | a named asset of the ten where the SDK's verifier backs an authorisation decision, with the read-back | a lane, on the apps or the web estate - a W6 sub-lane if it goes live |
| His Signal, read live | repo records 1.0; the programme needs 1.0 for paid reports | his HackerOne profile | one page read before any filing |
| The five apps and extensions | in scope, never read | a lane | after the SDK route is exhausted |
| `*.okx.com` and `*.oklink.com` | in scope, wildcards, high traffic, 5 req/s cap | not this lane's route | a separate target if ever taken |
| The web3 park | his 02:00 EET directive on 2026-12-07 stops web3 work for two days | 2026-12-09 02:00 EET, or a superseding entry in `_shared/OWNER-DIRECTIVES.md` | his word |

## 4. The next action if this file is the only thing a new agent reads

Before the first request, load `_knowledge/classes/knowledge/BUSINESS-LOGIC.md` and `_knowledge/classes/knowledge/RACE-CONDITIONS.md`: BL-2 is a value the client sends that the server never compares against what it should be, which is the fee and credit arithmetic here, and RACE-1 is a code redeemed once per request, so concurrent redemption credits more than once. `_knowledge/classes/knowledge/IDOR-ADMIN.md` covers the per-account object reads the API exposes.

Run S1 on the Aptos fee-payer verifier candidate: screen `coins/aptos` `SignedTransaction.Verify()` for the fee-payer and
multi-agent paths against sources a to g of `programmes/DUP-PLAN.md`, starting from
`programmes/okx/recon/APTOS_V2_FEEPAYER_VERIFIER.md`, and write the verdict into
`programmes/okx/findings/aptos-v2-feepayer-verifier/DUPECHECK.md`.

## 5. Stop numbers for this type

Copied from `_shared/METHOD-LAYER.md` section 4 on 2026-12-07. On this asset a "package" is read as one chain module
under `coins/` - our reading, marked as ours.

| Trigger | Meaning | Reopen if | Where we are |
| --- | --- | --- | --- |
| 3 packages in band, no candidate | change band | the payer changes tiers, or a new package ships | 0 modules read as packages; 2 candidates on disk, 1 dead |
| a class the payer excludes by name | kill at P0, do not read the code | the payer's rules change | not hit: the four OK-EX clauses do not name the classes on disk |
| a candidate with no oracle after two hours of trying to build one | park with the requirement named | an oracle can be built | hit on the TON candidate in substance: the oracle is a consumer, and none was found |

## 6. Change log

- 2026-12-07, S0 done: `scope.md` written from the programme's own pages; 10 in-scope assets, 7 out, `named list`, W4,
  abandon numbers copied. The quarantine recorded 2026-12-03 against `okx.com`'s help-page programme does not reach the
  OKG asset this lane works, and both readings are in the file.
- 2026-12-07, S1 partial: `ton-verifysignproof` screened and killed (KNOWN-OPEN: public issue `okx/go-wallet-sdk#141`,
  2026-09-06, mechanism still in `main`; and our own prior submission closed as duplicate). One of two candidates now
  carries a DUPECHECK.
- 2026-12-07, claim: the okx lane takes `programmes/okx/**` and this file. Patch to `_knowledge/LANES.md` sent with the
  first write.
