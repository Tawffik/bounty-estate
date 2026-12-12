# Owner words in a public repository: the exposure, the window, and what a fix can and cannot do

Written 2026-12-09, after his verbatim chat day-files were found at the tip of `Tawffik/bounty-targets`, a repository
that answers 200 to an unauthenticated request.

## What was exposed, and for how long

The window is not the commit dates. The repository became public at **00:03 EET on 2026-12-09**, confirmed from the
repository's own settings, so the clock starts there.

| file | committed | public from | public until | window |
| --- | --- | --- | --- | --- |
| `_shared/OWNER-WORDS-2026-12-07.md` | 2026-12-08 17:32:31 (`d864e84b`) | 2026-12-09 00:03 | 2026-12-09 07:34:09 | ~7h 31m |
| `_shared/OWNER-WORDS-2026-12-08.md` | 2026-12-08 17:33:07 (`0ebf38eb`) | 2026-12-09 00:03 | 2026-12-09 07:34:09 | ~7h 31m |
| `_shared/OWNER-WORDS-2026-12-09.md` | 2026-12-09 07:32:51 (`0e7177a7`) | 2026-12-09 07:32:51 | 2026-12-09 07:34:09 | ~1m 18s |
| `_shared/OWNER-WORDS-2026-12-06.md` | 2026-12-09 07:33:03 (`d15b9ae1`) | 2026-12-09 07:33:03 | 2026-12-09 07:34:09 | ~1m 6s |

**The number to quote: about seven and a half hours, for the 7 and 8 December files.**

The two Gmail addresses he typed were not new exposure: both already sit at the tip in `MEMORY.md`,
`_shared/ACCOUNTS.md`, `_shared/INSTALL-cloud.md`, `COMMITMENTS-2026-12-07-08.md` and `REDACTION-MANIFEST.md`. What the
day files added that is nowhere else is his sentences.

## What was done

`cc960af0a` (2026-12-09 07:34:09) replaced the four files with 24 lines of pointer to the private repository
`Tawffik/owner-words`; `04d684f7c` moved the rule, directive, design and voice-note files the same way. A removal at
the tip does not unpublish: the sentences remain fetchable from the commits above on a public repository.

## What a fix can and cannot do, in the owner's words and not a summary of them

- Making the repository private closes the exposure completely and immediately, breaks no clone and no sha, and leaves
  nothing addressable. This is the recommendation put to him.
- A history rewrite removes the commits from the branch, and two costs come with it: it rewrites every sha after
  2026-12-08 17:32, which breaks every existing clone and any lane holding a sha from that day; and GitHub keeps
  unreachable objects addressable by sha until GitHub Support purges them, so a rewrite has to be paired with a request
  to support. It also cannot recall anything already fetched.

**The decision is his.** Nothing here is a decision, and no force-push is authorised by this file.
