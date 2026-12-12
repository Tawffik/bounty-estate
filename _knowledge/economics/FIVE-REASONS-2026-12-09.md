# Five reasons our findings land, 2026-12-09

FINISH-LINES row 33: one line per reason a finding of ours came back as by-design or duplicate, each naming a finding
we hold. The material is `LEDGER-2026-12-08.md` - fourteen verified adverse answers at a path, one non-adverse worth
`$0` (`S-025`, a vendor-confirmed fix with no programme to pay for it), nothing paid. The reasons below are the
programme's own words, not ours; the finding named beside each is the one that produced them.

**1. Duplicate - the asset already carried this report.**
"duplicate of #3982920", four minutes after filing; "duplicate of #3740178"; "duplicate of #4008893". The finding:
three OKX reports on the same class, signature verification bypass, HackerOne `#4184635`, `#4221874` and `#4221973`
(ledger `S-016`, `S-017`, `S-018`; `_shared/FILING-RECORD-2026-12-06.md`). So: the duplicate check searches the web,
not the programme's own disclosed and resolved reports on the same asset, which is where all three of these were.

**2. Already known, or a setting the customer controls - there is no defect to fix.**
"Not Applicable: no security impact was identified; the webhook URLs are retrievable because the playbook is public,
and the playbook can be made private", and on the same row a duplicate of the existing `getStatusUpdates` IDOR. The
finding: `MM-1`, the playbook webhook URL read from a public playbook
(`programmes/mattermost/findings/MM-1-webhook-url-from-public-playbook/SUBMITTED.md`, ledger `S-001`). So: where the
answer can be "that is configuration", the report needs an effect the programme did not anticipate, or it is this
answer again. `S-011`, the loyalty endpoint answered "Informative, the team had already reviewed that behaviour as
intended by design", is the same shape and the same answer, and is not counted below because its verdict is in
conversation and not yet at a path.

**3. Not an Issue - the record shows no effect on anyone.**
"Not an Issue", bounty "Not eligible". The findings: the two Zoho Invoice reports, `Z-01` and `Z-02` (ledger rows;
`_shared/FILING-RECORD-2026-12-06.md`). So: a verdict with no reason attached is still a verdict, and these two are the
rows we cannot argue because the record does not say what the effect was.

**4. Out of scope as written - the words that exclude it are in the scope text.**
"verbose listings without sensitive information", and "API key leakage used for insensitive activities/actions". The
findings: the two Superdrug information-disclosure reports, `S-013` and `S-014` (`submissions/_SUBMITTED.md`,
`programmes/superdrug/05-lanes/duplicates-baseline.md`; ledger rows). So: the exclusion was readable before the report
was written, and a class that the scope names in its own words is not a lead.

**5. A significance rule - the class is admitted and the instance is not significant.**
"not significant enough", "not an accepted vulnerability type", "only changes an order status", "only changes a post's
status", and rule 4.2 with `AC:H` upheld on appeal. The findings: five Patchstack reports - `S-020` (rule 4.2,
information disclosure), `S-021` and `S-022` (broken access control, business logic / payment tampering) and `S-023`
and `S-024` (broken access control) - all in `_shared/FILING-RECORD-2026-12-06.md`. So: a significance-graded
single-record read is the one class where the payer grades the instance rather than the class, and it is the class we
keep choosing.

## The fourteen, so the five can be checked

| Reason | Rows | Count |
| --- | --- | --- |
| 1, duplicate | `S-016`, `S-017`, `S-018` | 3 |
| 2, already known or configuration | `S-001` (two verdicts on one row: duplicate, and no impact because it is a setting) | 1 |
| 3, Not an Issue | `Z-01`, `Z-02` | 2 |
| 4, out of scope as written | `S-013`, `S-014` | 2 |
| 5, a significance rule | `S-020`, `S-021`, `S-022`, `S-023`, `S-024` | 5 |
| not one of the five | `S-015` - informative because we withdrew it at our own request, so no programme reason applies | 1 |

Fourteen, matching the ledger's count. `S-025` is outside it: reproduced and fixed by the vendor, worth `$0` because no
programme pays for it, and the one answer that went our way.

`_shared/FILING-RECORD-2026-12-06.md` counts eleven answered filings rather than fourteen. The difference is the three
Intigriti rows above (`S-013`, `S-014`, `S-015`), which the ledger carries from `submissions/_SUBMITTED.md` and the
filing record does not count; no row disagrees, the two files count different sets.
