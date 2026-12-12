# Class knowledge - the page a lane loads before the first request

Load this after `_knowledge/METHOD.md` names the target's stage and after rule 71's stack line is written. One row per
class. The file holds the falsifier, the requests with their anchors, the paid and unpaid difference, and the reach on
our stacks.

| Class | File | First test | Our stack rows | Disclosed / paid |
| --- | --- | --- | --- | --- |
| SQL injection | [SQLI.md](SQLI.md) | A sort value that must change the result if it reaches the query | hybris-occ 10, 36; wordpress 49, 50; mattermost 81 | 1,660 / 58 |
| SSRF | [SSRF.md](SSRF.md) | A listener you control on the parameter that fetches | hybris-occ 41; hybris-platform 37 | 2,011 / 127 |
| IDOR and admin panels | [IDOR-ADMIN.md](IDOR-ADMIN.md) | Two accounts, one object, nothing else changed | hybris-occ 1, 35; mattermost 85, 86; hybris-platform 9, 18 | 1,854 / 183 |
| SSTI (template injection), LFI and RFI, header injection | [INJECTION-FAMILY.md](INJECTION-FAMILY.md) | The engine's own arithmetic probe in the field that renders | hybris-platform 11, 19; mattermost 82, 83; wordpress 52 | 86 with a bounty |
| Request smuggling and desync | [REQUEST-SMUGGLING.md](REQUEST-SMUGGLING.md) | A bad version string and an unknown transfer coding on the same host | hybris-occ 40; hybris-platform 9 | 300 / 38 |
| Cache poisoning and deception | [CACHE-DESYNC.md](CACHE-DESYNC.md) | Two identical requests, then the cache's own evidence of a stored copy | hybris-occ 3, 39 | 313 / 24 |
| Business logic | [BUSINESS-LOGIC.md](BUSINESS-LOGIC.md) | The legitimate run, recorded as a number | hybris-occ 29 to 35; wordpress 52; meddbase 57 | 2,627 / 504 |
| Mass assignment | [MASS-ASSIGNMENT.md](MASS-ASSIGNMENT.md) | One field the form does not send, added to the body | hybris-occ 29; wordpress 48 | 88 / 5 |
| Race conditions | [RACE-CONDITIONS.md](RACE-CONDITIONS.md) | The sequential second attempt, recorded before anything concurrent | hybris-occ 30, 31, 33; hybris-platform 42 | 1,781 / 34 |
| Upload and the file receiver | [UPLOAD.md](UPLOAD.md) | The empty multipart `POST`, then the fields its reply names | wordpress 52; mattermost 86 | not in the register |
| Cross-site scripting | [XSS.md](XSS.md) | The control term in the page's own data block, then a neighbouring parameter that changes the render | hybris-platform 19; spartacus 26; superdrug `C66` | not in the register |
| Unauthenticated reads on routes the front end hides | [ANON-READ.md](ANON-READ.md) | The route from the front end's own bundle with no credential, and the same route with the account's own token in the same minute | hybris-occ 13 | not in the register |
| OAuth artifact fixation | [OAUTH-CODE-FIXATION.md](OAUTH-CODE-FIXATION.md) | The fixed fallback key for an imported code, carrying a marker, and the redirect's `code` in the same minute | none mapped yet (`[A: none]`, section 4) | not in the register (bounty not awarded) |
| Account takeover | [ACCOUNT-TAKEOVER.md](ACCOUNT-TAKEOVER.md) | The composed flow ending in a session the attacker did not have, or the step in it that carries the takeover | register `S24`, `S25`, `S26` (hybris), `S66` (meddbase); no stack row yet | not counted in this lane |
| Account token lifecycle | [ACCOUNT-TOKEN-LIFECYCLE.md](ACCOUNT-TOKEN-LIFECYCLE.md) | A token whose signature, algorithm or key is chosen by the caller, or that survives the change meant to kill it | register `S31`, `S23`, `S66`; no stack row yet | not counted in this lane |
| Vertical role escalation | [AUTHZ-VERTICAL-ROLE.md](AUTHZ-VERTICAL-ROLE.md) | The value in the request that decides whether a low-privilege session reaches a function its role was never granted | register `S14` (hybris, ROLE_ADMINGROUP from a published sample secret); no stack row yet | not counted in this lane |
| Core code audit | [CORE-CODE-AUDIT.md](CORE-CODE-AUDIT.md) | A local build at the programme's commit, and a reproduction that runs | - | not in the register |

Template injection is not a separate file: it is `INJ-1` and `INJ-2` in `INJECTION-FAMILY.md`, read there beside
LFI, RFI and header injection. A separate file for template injection was considered on 2026-12-09 and refused for that reason, so a
lane looking for template injection has one place to look and it is named here.

If you already hold a finding and need the row that matches it, open [`../CATALOGUE.md`](../CATALOGUE.md): every row in
the tree, one line each, grouped by the family its shape belongs to. If you know the surface you are looking at rather
than the family, open [`../CAPABILITIES.md`](../CAPABILITIES.md) instead: the same rows, grouped by the surface a lane
names, with the word in each row that put it there. Both are generated from the rows by
`scripts/knowledge-catalogue.py`, so neither can drift from them without `--check` saying so.

`MEASURE.md` is the companion page: per class, what a lane does differently tomorrow, and the state that would show the change
happened. Load it after this page, not instead of it.

Disclosed / paid is the class's aggregate from the register (`X65` to `X73`): a prior on the class, not a promise about a
programme, and a disclosed report with no public award is not an N/A.

- Work the classes the stack reaches, then in the order the paid column suggests. A Go service has the SQL and path rows;
  a commerce estate behind a CDN has the cache and desync rows and a sort parameter.
- Run section 1 before any payload. It is written to close the class on that route, and the cheapest close is the best
  result of a day.
- `unmeasured` is the word for a test that could not be made to move, and it is not closed. Fourteen `Tested against` cells
  are filled on this tree (2026-12-09): seven in the class files (`IDOR-5`, `IDOR-6`, `IDOR-7`, `ADMIN-3`, `BL-7`, `UPL-1`,
  `XSS-1`) and seven on the class axis (`C21`, `C41`, `C52`, `C61`, `C62`, `C66`, `C67`).
- Land the result in the row it came from, in the same commit, which is rule 61's loop back.

This does not decide the target (that is `_knowledge/targets/README.md` and the programme's `PIPELINE.md`) and it does not
replace `classes/PRIMITIVES.md`, whose `C` rows are the techniques; these files are the requests and the verdicts.

## The state of our own work on a class

`_knowledge/classes/state/` holds one file per class the estate works, thirteen of them: the twelve classes in this
directory plus incomplete-fix. Each carries the state, the evidence, the precondition or falsifier, and why the work is
where it is. It is deliberately outside this directory, because every file here is a class-knowledge file and has to
carry a Shape table; a state file that invented one would be a technique row nobody ran. A class with nothing held says
so in an explicit empty row, because a missing file reads as "not tried" and an empty row reads as "nothing here".

## The procedure layer

A class page here says what closes a class, what the paid report had and what our record holds on it. When a lane needs
the numbered requests for the class in front of it, it loads `playbooks/INDEX.md`, which maps each class to a skill file
with a test procedure, a control, a false-positive section and its sources. This page first, that one for the class.

Two rules keep the two layers apart, and they are rules rather than descriptions because a description drifts the first
time a lane is in a hurry.

- **A class page here may not carry a numbered request sequence of its own.** A `TEST` block that exists is a record of
  what was run and what it closed, and it names the skill the sendable sequence lives in. A class with no skill yet says
  so in its section 7 and takes the gap below; it does not grow a second procedure beside the skill.
- **One home per gap.** A missing primitive row is recorded in `../PRIMITIVE-GAPS.md`. A missing class skill is recorded
  in the gap list in `playbooks/INDEX.md`. Neither list restates the other's items, so a gap is written in one place and
  found in one place.

## What a recorded result must carry

A result is only as good as the observation behind it, and a recorded result that cannot say what its own observation
failed to separate is how a cell that looked closed turns out to be wrong. The daily-attempts lane found the shape on
2026-12-10: a 136-byte body with an empty `entries` array was read as "the list is genuinely empty", and the same route
answered 36,997 bytes carrying the entry from a session that never held the cached copy the first read came from.
Nothing about the first reading was false. It could not tell its two cases apart.

So a block carries one more field, `AMBIGUOUS`, in this order, on one line:

    AMBIGUOUS: <the reading> cannot separate <case A> from <case B>; separated by <the observation that does>.

and `AMBIGUOUS: none` when the block's observation separates its own cases, which is the common answer and costs a word.
Three parts, one line, filled while the attempt is open rather than reconstructed afterwards: a field that wants an essay
gets `n/a`, and a gate that rejects its own output is worse than no gate.

Every block written or touched from 2026-12-10 carries it. The seventeen blocks that predate it, ten in
`IDOR-ADMIN.md` and seven in `BUSINESS-LOGIC.md`, carry it when next touched, and that number is meant to reach zero.
