# CASA AL1 evidence pack

An instrument that turns the published CASA test list into an evidence report, plus the record of one end-to-end run against a real application.

## Files

- `extract_requirements.py` — parses the App Defense Alliance CASA Test Guide into `requirements.json`. Every field (evidence the guide asks the client for, test procedure, pass condition) is copied, not inferred, and the source file's sha256 is recorded so a client can diff our data against the published document.
- `requirements.json` — 55 numbered tests as data, extracted 6 Dec 2026 from the guide's v2.1.1 (3 Jun 2026).
- `casa_audit.py` — the runner. Reads a source tree, runs the mapped check for each requirement, and records file, line and the exact text that decided every PASS and FAIL. Requirements with no automatable check are marked MANUAL and carry the guide's own evidence request.
- `merge_report.py` — folds a human pass (`manual_evidence.json`) into the automated output and writes the client-facing report.
- `runs/connectivity-app/` — one complete run: `evidence.json` (machine), `manual_evidence.json` (human), `report.md` (automated only), `report-final.md` (what a client would receive).

## Run it

```
python3 extract_requirements.py "/path/to/CASA Test Guide.md"
python3 casa_audit.py --target /path/to/app --out runs/<name> [--url https://host] [--offline]
python3 merge_report.py runs/<name>
```

## What it is

- 22 of the 55 requirements are decided from source, with line-level evidence.
- 2 are flagged for human review, and the flag is a candidate, not a verdict: in the one run recorded here, one of the two flags was a false positive.
- 31 cannot be decided from source and produce the exact artifact request the client has to answer.
- Documentation is excluded from scanning on purpose. A README claiming a control is not evidence of the control.

## What it is not

No dynamic testing, no severity scoring, no judgement. It produces evidence and named gaps. The reviewer decides, and the report says so.
