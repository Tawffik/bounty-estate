# Citation verifier

Resolves every citation the estate makes against the thing it names, never
against a copy of it. Built after a record in `scope-data/approvals.yaml` cited
Telegram message 136458463 at 2026-12-15 12:25 EET and quoted words that message
does not contain.

## What it checks

| form | what it resolves | what it asserts |
| --- | --- | --- |
| `message` | the message id, anchored where the transcript answers it (`telegram react --message-id N` / `send --reply-to-message-id N`), taking the last inbound Telegram event before that anchor | the quoted words appear in the message; the cited time is within 90s of the message's time |
| `commit` | the cited 7-40 hex hash, as a ref in the repository that cites it | it exists in that repository's history |
| `file` | a `path` or `path:line` claim, at the cited ref | the file exists and the line exists; a path outside the repo's own top level is reported `external`, never passed |
| `gate` | a script/test name | it exists in the repo, and the verdict reports its docstring, its named checks and its assertion count |

Exit codes: `0` every citation resolved, `1` at least one wrong, `2` could not
measure (nothing wrong, at least one unverifiable), `3` refused.

A citation that cannot be checked never counts as passing. An unresolved message
id, a repository the connector cannot reach, or a missing transcript is
`unverifiable`, which makes the run exit 2.

## Usage

    # where the tools CLI exists (private repos, transcript, commit refs)
    python3 verify.py scan  --repo scope-data --root /tmp/estate/scope-data --out cites.json
    python3 verify.py resolve --citations cites.json --out transcript.json
    python3 verify.py check --repo scope-data --root /tmp/estate/scope-data \
        --report report.json --transcript transcript.json --files api --commits api

    # where the repo is a local clone with history
    python3 verify.py check --repo bounty-estate --root /tmp/repos/bounty-estate \
        --report report.json --files local --commits git

`--files api` reads through `tools github get-file-content`, so it works for
private repositories and is the source of truth. `--files local` reads a local
copy and is faster, but a copy fetched incompletely reports existing files as
missing: on this estate a local-copy pass produced 743 wrong verdicts where the
same pass against the API produced 15 for the same repositories. Use local
copies for the scan, the API for the verdicts.

## Seeded tests

    python3 run_tests.py

Plants one failure mode per case in a fixture repo and asserts both the verdict
and the exit code: quoted words that are not in the message, a hash that is not
in the history, a file that does not exist, a gate that does not exist, a source
that cannot be reached (exit 2), and a clean set (exit 0).

## Known limits

- The transcript has no Telegram id column. A message id is resolved through the
  anchor where the agent answered it, so an id the transcript never answers is
  `unverifiable`, not wrong. Nine inbound messages inside the 900s before an
  anchor are kept as candidates so an ambiguous anchor stays visible.
- A commit cited inside one repo but belonging to another is reported "not in
  this repository's history". That is what the citation literally claims; the
  cross-repo reading is a judgement for the owning lane.
- A citation that quotes no words and names only a date ("owner, relayed in
  chat 2026-12-03") cannot be decided mechanically. It is extracted but not
  passed.

## Structural limits

**The transcript has no Telegram id column.** A cited message id is only
resolvable through the tool call where the agent answered it (`telegram react
--message-id N` or `send --reply-to-message-id N`), and the message is the last
inbound Telegram event before that anchor. Any citation of a message nobody
answered cannot ever be checked, by this tool or any other that reads the
transcript. Two ids already sit in that state - `bounty-targets/MEMORY.md:14`
cites 82837783 and `agent-reference/HIS-WORDS/VOICE-LOG.md:7` cites 82384843 -
and they are `unverifiable` permanently, not pending. That is a structural limit
on how much of this record can ever be verified, not a defect in the checker.

**A cross-repository verdict needs a complete index.** A path that is not in the
citing repository and not in the estate index is `wrong` only when every
repository it could name is fully indexed; otherwise it is `unverifiable` and
says which repository has not been indexed yet. An index that covers 35 of 99
repositories can prove a path exists, not that it exists nowhere.

**Historical citations are not decidable at HEAD.** A file named in a changelog,
audit, register or recovery document may have been deleted since; a miss there is
`unverifiable` with that reason rather than `wrong`.

## Not yet built: commit authorship

Every lane commits through the browser signed in as him, so commits land authored
"Tawffik". The authorship scan is a separate number from the citation counts: for
each repository, list commits authored as him whose message does not state that a
lane made it and under whose instruction. It needs commit history, which the
connector cannot list: public repositories work from a local clone
(`git log --format='%an%x09%s'`), private repositories need the browser's commits
page one repository at a time. Not implemented in this slice.

## Coverage after this slice

Repositories listed: 99. Trees indexed for the estate index: 35. File contents
fetched for private repositories: 24 of 61. Checked against the API: 10
repositories. Every repository not in that list is `pending` in `state.json`.

## A rule for anyone building an index of this estate

**A listing with an "N more entries omitted" line is not a tree.** The connector's
directory listing returns 20 entries per directory and then says how many it left
out; a walker that trusts it measures the listing. The first index built here that
way found 2,166 paths across 38 repositories; the same index built from git clones
found 44,494 across 99. Every verdict computed against the small one was suspect,
and one published count had to be withdrawn because of it.

Build the index from clones (`git clone --depth 1` is enough for a tree) or from
anything that returns the whole directory, and state the denominator next to any
count: 99 repositories, N citations, M resolved.
