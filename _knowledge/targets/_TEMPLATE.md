# PIPELINE.md - <target>

**Stage: S<n> - <stage name>.** Set by `<lane>` on `<date>`, checked against `_knowledge/METHOD.md`.
**Programme folder:** `programmes/<target>/`. **Type:** W<n> (`_shared/METHOD-LAYER.md` section 2).
**Ledger source:** `programmes/<target>/LEDGER.json` compiled `<timestamp>`, where the programme has one.

The stage is the lowest stage in `_knowledge/METHOD.md` that is not done. A stage further on that already has work in it
is recorded in its own row as `partial`, and the work is kept. A target is never promoted past a stage that cannot be
marked done.
A target that stops keeps its stage and names its ending: filed, or closed with the programme clause or the failed proof
that ended it. "Paused" and "parked" are not endings and the target stays this lane's open one.

## 1. Stage state

| Stage | State | The number that proves it | Where it is written |
| --- | --- | --- | --- |
| S0 Authorisation | done / partial / n/a / not done | quotes with dates: <n>; in-scope assets: <n>; wildcard or named list: <answer> | `programmes/<target>/scope.md` |
| S1 Duplicate floor | | candidates with a DUPECHECK: <n> of <n> | `findings/*/DUPECHECK.md` |
| S2 Estate recon | | hosts: <n>; per technique: T-a <n>, T-b <n>, T-c <n>, T-d <n>; host rows with an empty cell: <n> | `recon/`, `ASSET-MAP.md` |
| S3 Endpoint inventory | | per domain, seen / recorded: <n>/<n>; assets with an inventory: <n> of <n> | `ENDPOINTS.md` |
| S4 Identity map | | ways in: <n>; identities held: <n>; object types mapped: <n> of <n> | `IDENTITY.md` |
| S5 Sweep | | tested rows / total rows: <n>/<n>; cells terminal: <n> of <n>; leads: <n> | `LEDGER.json` |
| S6 Chains | | candidates with a chain file: <n>; filed: <n> | `findings/*/` |

## 2. What is enumerated, with counts

| What | Count | Read from |
| --- | --- | --- |
| in-scope domains | | |
| hosts, by technique | | |
| assets with a surface inventory | | |
| endpoints recorded, per domain | | |
| identities held | | |
| object types | | |
| bundles read, with hash | | |
| third-party services named | | |
| internal endpoint strings found in client code | | |

## 3. What is dark

The part that matters. A file that lists only progress reads as coverage when it is not.

| What is dark | Why it is dark | What would close it | Tool or decision it needs |
| --- | --- | --- | --- |
| | | | |

## 4. The next action if this file is the only thing a new agent reads

One step, imperative, with the file it starts from.

## 5. Stop numbers for this type

Copied from `_shared/METHOD-LAYER.md` section 4 at S0, with the date. Then the distance from them today.

| Trigger | Meaning | Reopen if | Where we are |
| --- | --- | --- | --- |

## 6. Entry-point item and weak items kept

Two fields the owner requires from every lane (2026-12-07 15:40, `_knowledge/METHOD.md`). A lane that leaves this section
empty has not finished a pass, because a pass that produced only class rows produced half of what it owes.

| Field | Value |
| --- | --- |
| Entry-point item this pass | one named asset or named query, never a category - "the signup form at <host>", not "look at identity" |
| Weak items kept | <n>, each with the reason it is weak, and where it is written down |

## 7. Change log

Newest first. One line per change: date, stage, the number that moved, and who moved it.
