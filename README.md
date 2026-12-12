# bounty-targets - public export

This is an export of a private repository, `Tawffik/bounty-targets`, taken from commit
`8bd3935498f4dfb7bf642e910e9a65e9f366952f` on 2026-12-12. It has no history: one commit, holding the tree as it stood at that commit, minus the
material listed below. The private repository remains the record; this copy is for reading.

## What was left out, and why

| Left out | Why |
| --- | --- |
| `programmes/` | Per-programme work for bug bounty programmes: other companies' assets, captured evidence and findings. Not the owner's to republish, and some of it is not disclosed yet. |
| `_ingest/` | Raw third-party feeds (scope snapshots, Notion and export dumps) as they arrived. |
| `docs/RECORD-ALL-2026-12-12.md`, `_shared/HEARD.md`, `_shared/DAILY/`, `_shared/TIMELINE.md`, `_shared/VOICE-AUDIO-*` | The owner's private conversation record: his messages, his voice notes, his contact details. Personal, not method. |
| `estate/vault/` | Notes about the owner's own accounts and access. |
| `submissions/`, `research/` | Filed reports and working notes that name programmes and their assets. |

Values that match a credential shape were replaced in place with `redacted: provider key` or
`redacted: provider token`; no file was deleted for a redaction.

## What is here

The method and the tooling: `methodology/`, `playbooks/`, `_knowledge/`, `tools/`, `scripts/`, `radar/`,
`wordlists/`, and the general docs under `docs/`.

`tools/check_secrets.py` is the gate this repository runs on itself: it reads a tree and prints path, line and
pattern name for anything that looks like a credential, never the value.

## A known limitation

A few files here reference paths that exist only in the private repository (`docs/RECORD-ALL-*`,
`_shared/HEARD.md`, `docs/chat/`). Those references are left as they are rather than rewritten, because rewriting
them would break the citations they point at.
