# Gate: DUPE-RECORD

**What it protects.** A filing built on a duplicate check nobody recorded. The estate already lost one report this way:
O-17 was marked a duplicate of a prior report whose existence a signed-out browser hid, and the DUPECHECK column that
would have shown it stayed open (`submissions/OUTCOMES.md`, O-17).

**What it refuses.** Any candidate directory that holds a `REPORT.md` whose `DUPECHECK.md` does not carry at least two
complete `searched / where / when / returned` blocks and a verdict line.

**How it runs.**

    python3 scripts/dupe_record_check.py            # prints the table, exits 1 if a filed candidate is not ready

**How to wire it.** In `scripts/gate-loop.py`, the `GATES` list holds one tuple per gate. Add:

    ("dupe-record", "scripts/dupe_record_check.py", "a candidate with a REPORT.md carries a recorded duplicate check"),

and add its MODES entry beside the others in `scripts/gate-modes.py`.

**What it does not do.** It does not judge whether the search was good enough, and it cannot read a source that needs a
signed-in session. A block that says `returned: nothing matching this route` passes the gate and can still be wrong; the
`cannot tell` verdict exists for that case and blocks the filing instead.
