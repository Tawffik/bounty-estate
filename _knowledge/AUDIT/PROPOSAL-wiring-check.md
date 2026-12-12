# Proposal: one check that makes the wiring fail loudly

From the knowledge lane, 2026-12-08. A proposal, not a build. Measured against HEAD on 2026-12-08, 23:15 EET, files read
individually through the API.

The wiring unwires because nothing fails when it is missing. Two facts, both checkable in the tree tonight:

- **No rule anywhere reads the pointer.** `AGENTS.md`, `_knowledge/METHOD.md`, `playbooks/recon.md` and
  `_knowledge/CONTRACT.md` are what a lane reads before work. Nothing in the repo asserts that any of them mentions the
  knowledge tree, so an edit that deletes the mention is a silent edit.
- **The one gate that does read those files is not in the workflow.** `scripts/knowledge-lint.py` now walks
  `_knowledge/classes/knowledge/`, has an L11 rule for those files and knows the two pages that hold no row. It is a good
  gate and it is not wired: `.github/workflows/harness.yml` runs `knowledge-join-gate.py`, `index_lint.py`,
  `rules_index.py`, `gen_start_here.py` and `zt_gate.py` on push, and does not run `knowledge-lint.py` at all.

So the check is one script plus one line, and it would have caught the unwiring the first time, because the failure would
have been a red step on the push that did it.

## 1. The single check, and where it lives

`scripts/knowledge-wiring.py`, invoked from `.github/workflows/harness.yml` beside `index_lint.py`, and
`scripts/knowledge-lint.py --gate` added to the same workflow. The second line is one word and it is the difference between
a gate and a habit.

The wiring script reads one manifest, `scripts/knowledge-wiring.toml`, that lists the edges as data: the five entry points,
the page each must name, and the section of each file the name must sit in. Adding a sixth entry point later is a manifest
row, not a code change, which is the property that keeps this from being rewritten every time the tree moves.

## 2. What it asserts, so a comment or an empty stub cannot satisfy it

1. **The pointer exists where a lane reads it.** For each entry point, the literal `classes/knowledge/INDEX.md` must appear
   inside the named section: the read-order list in `AGENTS.md`, the S5 section of `METHOD.md`, the opening block of
   `recon.md` before its first heading, the read-order section of `CONTRACT.md`. HTML comments and fenced code blocks are
   stripped before the search, so a pointer in a comment or in an example does not count, and a pointer in a footnote or a
   changelog at the bottom does not count because it is outside the section span.
2. **The index and the directory are a bijection.** Every `.md` file in `classes/knowledge/` except `INDEX.md` is named in
   `INDEX.md`, and every name in `INDEX.md` exists. A stub index naming nothing fails; a file added without a row fails.
3. **Every id a knowledge file names is a row.** Each `C\d+` in those files must exist as a row in `classes/PRIMITIVES.md`.
   A planned id fails until it lands, which is the point: tonight one file names `C63`, which is not a row.
4. **Every anchor resolves.** Each `[A: KEY "fragment" captures/path]` must have its KEY in `SOURCES.md` with a URL and its
   fragment byte-verbatim in the stored capture. This is `knowledge-lint.py`'s existing resolver, imported rather than
   reimplemented, so there is one definition of "resolves".
5. **Every count in `README.md` is a recount.** The per-axis and per-stack `F`/`D`/`P` numbers and the row totals are
   recomputed from the cells and compared. A hand-typed number fails the next time a row moves.
6. **No bare basename is ambiguous.** A file the manifest refers to by bare name must be unique in the tree. Today there are
   two `MEASURE.md` (`_shared/MEASURE.md` and `classes/knowledge/MEASURE.md`); both current references are path-qualified,
   so this passes, and it is one careless sentence from failing.

Exit 1 on any failure, `--report` prints counts per rule in the same shape as `knowledge-lint.py --report`, so a scheduled
run produces a comparable line each week.

## 3. Who runs it, on what schedule

- **Owner:** the harness gate lane, which already owns `knowledge-lint.py` and the `zt_*.py` gates (`_knowledge/LANES.md`,
  the harness gate row).
- **On every push**, from the existing workflow. This is the one that matters: the next agent that edits `METHOD.md` and
  drops the pointer gets a red step on its own commit instead of a silent loss.
- **Weekly, by a task agent**, not by hand: `knowledge-wiring.py --report` and `knowledge-lint.py --gate` against HEAD, one
  dated line with the six counts appended to the audit record, and a report only when a count moves. Weekly is enough
  because pointer drift needs an edit, and edits are covered by the push gate; the weekly run catches what bypasses it,
  which here is real: the owner pushes to main directly, and merges resolved in the web UI never run a local script.

## 4. What fails today, counted

| Assertion | State tonight | Count |
| --- | --- | --- |
| 1. Pointer in each entry point | `METHOD.md` has it (S5, line 197). `AGENTS.md` 0, `CONTRACT.md` 0, `LANES.md` 0 for the index (it names the directory in a lane row), `recon.md` names one class file and not the index | **4 of 5 fail** |
| 2. Index bijection | all nine class files named; `MEASURE.md` is not named in `INDEX.md` | **1 gap** |
| 3. Ids resolve | `CACHE-DESYNC.md` names `C63`; rows are `C1`-`C62` | **1 fail** |
| 4. Anchors resolve | the nine files carry 50 anchors; `knowledge-lint.py --report` on a full local copy returns L1-L9 zero for them | 0 |
| 5. Counts are recounts | 86 rows at F 5 / D 40 / P 41 and 62 at F 30 / D 24 / P 8, recomputed cell by cell, match `README.md` exactly | 0 |
| 6. Basenames unique | `MEASURE.md` twice in the tree | **1 latent** |
| The gate itself | `knowledge-lint.py` invoked by `harness.yml` | **0 of 1** |

Seven hard or latent failures, six of them fixed by writing one manifest and adding two lines to a workflow. The seventh,
the missing `MEASURE.md` row in `INDEX.md`, is a one-line edit I can send as a patch on request.

The reason to do this one rather than a broader "knowledge health" check: every failure above is a pointer or a count, both
of which are cheap to assert and impossible to fake, and neither of which any existing script looks at. The heavy part of
the tree, the rows and their anchors, is already gated by `knowledge-lint.py`. It just has to be switched on.
