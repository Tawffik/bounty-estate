# METHOD.md - the order a target is worked in, and the gate

**Read this with your target's ledger open: `_knowledge/targets/<target>/PIPELINE.md`.** This file says which stage comes
next and what has to be true before the target leaves it. The ledger says which stage the target is actually in.

This file is the gate, not the method. The how already exists and is not restated here:

| The question | The file that answers it |
| --- | --- |
| how is recon done, which technique wins, what kills a host | [`playbooks/recon.md`](../playbooks/recon.md) |
| which vector, in what form, with what evidence | [`_shared/RECON-OSINT.md`](../_shared/RECON-OSINT.md) |
| how many hours this type of target gets per phase, and when to stop | [`_shared/METHOD-LAYER.md`](../_shared/METHOD-LAYER.md) v2.0 |
| is it a duplicate | [`programmes/DUP-PLAN.md`](../programmes/DUP-PLAN.md) |
| what the report has to say, and what gets it rejected | [`from-finding-to-paid/`](from-finding-to-paid/README.md) |
| what counts as done, and what grade a claim carries | [`WORKING-STANDARD.md`](../WORKING-STANDARD.md) |

Where this file and one of those disagree, those files own the detail and this file owns the order. Where this file names
a stage and a playbook names a phase (P1 to P6), the stage is the gate and the phase is the budget.

## The two rules that make this a gate

1. **A target is in exactly one stage, and that stage is written down.** `_knowledge/targets/<target>/PIPELINE.md` holds
   it. A target with no ledger has not entered the pipeline, and the work on it is a reading, not a hunt.
2. **A stage ends only when its done-criterion is met, and the check is recorded.** The ledger carries the number that
   proves it and the date it was counted. "Looked at it" is not a check. A stage that cannot be marked done keeps the
   target in that stage: it does not move forward because the lane is bored, and it does not move sideways because
   something shinier appeared.

That second rule is the whole point. Rules 50 and 60 in `_shared/OWNER-RULES.md` say to work the targets that already
have recon and to hold one target for a day or two, deep on every axis the recon names. A target that is entered wherever
it is reachable and left when it stops being interesting breaks both, and nothing in the repo could tell that it had
happened. This file is what tells.

## An identical response is not a negative until a control proves the request was processed

Added 2026-12-08, from the Hubstaff account-host attempt (`programmes/hubstaff/attempts/2026-12-08-account-host-classes.md`
section 4). A differential that comes back identical because both requests were no-ops is the false negative that costs a
lane a finding, and it reads exactly like a clean negative in the write-up.

The lane posted `user[email]` at a form whose field is plain `email`. Both submissions were silently ignored, both answered
200 with an identical body, and the first version of that record would have closed a class it had not tested. What exposed
it was reading the field list off the form, and what settled it was not another response comparison but the mail that
arrived for the registered address and not for the other.

**The rule.** Every identical-response result carries, in the same row, the control that shows the request was processed -
a mail that arrived, a value that changed on a re-read, a count that moved, a response that differs when one field is
deliberately wrong. Without that control the row is `UNMEASURED`, not closed, and the write-up says so. A class closed on
an uncontrolled identical response is a class that will be worked twice.

**The rule's twin.** A tool's verdict is a reason to look, not a finding. On 2026-12-08 the secret scan flagged a
quoted Shodan dork that names a `Set-Cookie` header and a tips note's example request body, and both were redacted as
if they were values. Neither was: a header name inside a query is a search term, and `victim@mail.com` with `x` is the
tip's placeholder. Two of his notes were altered for nothing. It is the identical response in another costume -
something came back and it took a reading to learn what it was - so read the cell before acting on the hit, and when
the tool is wrong change the tool's rule with the reason written down, rather than editing the record to quiet it.

**The rule's proof.** A check that has never been seen to refuse is not a check, and a seeded case that passes
while the defect it was written for is still in the code proves nothing. On 2026-12-10 two cases in
`scripts/knowledge-wiring.py --prove` were written for one defect - a lookbehind that read the tail of a hyphenated
relative path as a bare basename - and both had to be rebuilt before they meant anything. The W3 case planted a relative
link to a hyphenated page and passed with the bad lookbehind still in place, because the index it seeded named one file of
that shape and nothing else. The W6 case planted the same line and passed for a second reason: W6 refuses only when a
watched basename is ambiguous in the tree, and the seeded tree held a single `MEASURE.md`, so there was nothing to be
ambiguous about until a second file of that name was planted beside it. Both were then run against a copy of the script
with the fix reverted, and each failed on its own case and no other.

So the proof of a seeded case is not that the tree goes green with the fix. It is that the tree goes red without it, on
that case, with the message the case was written to see. A case that cannot be made to fail that way would never have
caught the defect it names, and the fix it guards is unproven however green the run looks. This is the same failure as an
uncontrolled identical response, one level up: the run came back and it took a reading to learn what it was.

**The dupecheck gate.** A pack is not ready until both duplicate columns are closed - the programme's disclosed list read
signed in, and the estate's own filing record read row by row - and a pack that cannot name the date each was read is not
ready. On 2026-12-08 a pack was built, hashed and called ready for a Mattermost finding the programme had already received
and answered the day before, while its own DUPECHECK.md said in a table that the column was open and in its verdict that it
was closed. A reader acts on the verdict. The six rules, and the failure they were drawn from, are in
`_shared/DUPECHECK-GATE-2026-12-08.md`. The third is the one to carry: a caveat is not a gate. The seventh rule was added on the same night, from the same
finding: a claim about what a system returns is read against the struct or the captured body before a pack rests on it,
and a sentence that has survived three documents has been copied rather than checked.

## The pipeline

Seven stages, in this order, every target. `Silent` means no finding may be filed from it (see the filing rule below).

| Stage | The question it answers | Done when, and how someone else checks it | Silent |
| --- | --- | --- | --- |
| **S0 Authorisation** | May we work this at all, and what exactly is in scope? | the exclusion list and the in-scope list are quoted with the date read; every in-scope asset carries the sentence that authorises it; the wildcard question is answered `wildcard` or `named list`; the target type (W1 to W6) is named; the abandon numbers are copied in | yes |
| **S1 Duplicate floor** | Has this asset and this class already been reported? | a `DUPECHECK.md` exists for the asset and class, or the ledger records the search that was run: sources, dates, result | yes |
| **S2 Estate recon** | What exists, and what does each asset talk to? | every in-scope domain has a dated host list with a source per name; every host row has a technique, a first-seen date and a live-or-refused answer; every asset row names its auth model, its third parties, its render split and the bundle it was read from; zero empty cells | yes |
| **S3 Endpoint inventory** | Is every main domain fully enumerated, not sampled? | the enumeration list is a file, and `recorded / seen = 1` per domain: every item is an `ENDPOINTS.md` row or an exclusion with a reason; every row has what it takes and what it returns | yes |
| **S4 Identity and permission map** | Who can reach what, and as whom? | every way in is a row with a test state; the identities we hold are counted with their roles; the object model has one row per object type with its owner field and the endpoint that returns it | yes |
| **S5 Endpoint sweep, connected** | What does each row do at each identity, and which rows disagree? | `tested rows / total rows` is recorded per asset; every untested row carries a reason and a date; every defect is a lead with an id and the rows it connects to | leads only |
| **S6 The chain** | What does one causal sequence do end to end, with a read-back? | one file carries the exact requests in order, the two observations that disagree, the read-back at each step, the control case, and the paragraph on what an attacker does not get; another agent can re-run it cold | **no, file from here** |

**An inferred alias, our reading rather than his words.** The owner names three stages - recon flow, synth,
attacks - and we read them as recon flow = S2 and S3, synth = S4 and S5, attacks = S6, with S0 and S1 as the gates
that sit before all three rather than stages of their own. The mapping is inferred from his account of the method,
not quoted from him; if he corrects it, the correction replaces this line and nothing else moves.

## Stage by stage

### S0 - Authorisation and scope

**Consumes.** The programme page as it stands today.
**Produces.** `programmes/<target>/TARGET.md` (or `scope.md` where that is the name in use): the in-scope assets, the
exclusion list quoted, the reward bands, the date each was read. Plus the ledger's S0 row.
**Done when.** Four things are countable and one is a word:
- two quotes with dates: what is in scope, what is excluded;
- one line per in-scope asset, and the authorising sentence beside it;
- the wildcard question answered in one word: `wildcard` or `named list`;
- the type named, W1 to W6, with the six answers in `_shared/METHOD-LAYER.md` section 1 written down;
- the abandon numbers for that type copied into the ledger from section 4 of the same file.
**Check.** A reader counts the quotes, counts the assets, finds the six answers and the copied numbers. An in-scope asset
with no authorising sentence means the stage is not done.
**How.** `playbooks/recon.md` field 2 and `_shared/METHOD-LAYER.md` section 3 rule 1: the exclusion list, not the payout
table, is the real scope document.
**Tools.** A browser, and the programme page. Nothing else is needed and nothing else may substitute: a second-hand scope
list is how `okx` came to sit in the repo while its own terms record `blocked_by_program_terms`.

### S1 - The duplicate floor

**Consumes.** The asset and the class, from S0 and S2.
**Produces.** `programmes/<target>/findings/<candidate>/DUPECHECK.md`, or the ledger's search record before a candidate
exists.
**Done when.** Sources a to g of `programmes/DUP-PLAN.md` are each named with the date searched and the result, and the
programme's own known-issues and hall-of-fame pages are among them. Before a candidate exists, the ledger records the
same search at asset and class level, with dates.
**Check.** Count the sources, look for an undated one. A duplicate check with no dates is a memory, not a check.
**How.** `programmes/DUP-PLAN.md`, including step 0b, the demonstrated consequence. `_shared/METHOD-LAYER.md` section 3
rule 2 puts this before the first hour of testing, and this stage is why.
**Tools.** The browser, the platforms' own search, GitHub code search. No gap.

### S2 - Estate recon

**Consumes.** The in-scope asset list from S0.
**Produces.** A dated host list per in-scope domain, an asset map (what each host is and what it talks to), and the
endpoint strings found in client code.
**Done when**, per in-scope domain:
- a dated snapshot with a host count, and the source that produced each name (T-a to T-d, from `playbooks/recon.md`
  field 5), with hosts per technique counted separately;
- every host row carries: technique, first-seen date, and one of `TLS response recorded` or `refused, status <code>,
  sha256 <hash>`;
- every asset row answers four things: the auth model, what it talks to (third-party services, APIs, identity providers,
  storage, mail), the render split (server-side or client-side), and the bundle hash and date it was read from;
- every asset whose render split is client-side carries the seven answers from the lane brief's "Before a hunt path"
  section, each with the grep and the count that produced it: the address book, the destination argument of the lowest
  write call, the four sink counts, the parameter list from the route configs, whether the control can move, the vendor's
  own index that named the values, and the services the bundle names; and no negative rests on a value the lane invented;
- every internal endpoint string found in client code is a row in `ENDPOINTS.md` with the bundle hash it came from;
- the two control answers from field 7 of `playbooks/recon.md` are written down: a host known to exist appears, a host
  known to be out of scope does not (decision **D-11**, `Tawffik/project-brain`, `decisions.md` line 20: no automatic exploitation, and no hunting outside a confirmed programme's scope).
**Check.** Count the rows with an empty cell. It must be zero. Count hosts per technique and compare with the previous
snapshot: the difference is the estate's growth and it is the only liveness test the box can run.
**How.** `playbooks/recon.md` for the order (T-a, then T-b, then T-d, then T-c last), `_shared/RECON-OSINT.md` for the
vectors R1 to R20.
**Tools we hold.** The cloud browser with his real sessions (the strongest thing here for authenticated reach), the
integrations' own search, `web_fetch` for archived bundles and public pages.
**Tools we lack, named.** `subfinder`, `amass`, `Chaos`, `gau`, `katana`, `waybackurls`: named as additions in
`playbooks/recon.md` field 12 and not installed (`_shared/CAPABILITIES.md` section 1 records the harness as the only
machinery in the estate). `SecurityTrails` at $500 a month, `Censys`, `Shodan` API: not installed, no budget. Until they
are, "full enumeration" means full over what certificate transparency, public archives and code search return, and the
ledger says so in those words. Do not write a process around a tool we do not have: name the gap in the ledger's dark
table and cap the stage at what the sources returned.

**A name list is not a surface map (2026-12-10).** Certificate transparency is the cheapest way to learn what exists
under a wildcard, and it answers only half the question. Run over `superdrug.com` it returned 45 names in one call; 37
of them answered on a single `GET /` and 8 did not resolve at all, which the name list could not have told us. It also
cannot say which names are pre-production: `gp11022025.superdrug.com` reads like a ticket number and nothing in CT
marks it as a `-dev-01` Front Door endpoint, while `appt-uat.healthclinics.superdrug.com` announces itself in the name.
Enumerate with CT, then let the response classify the host, and never treat the list as an inventory of surface. One
more trap from the same read: `mta-sts.*` resolves even where the parent name does not, because a wildcard record
covers that family, so a name that answers is not evidence that anything of the parent's exists.

### S3 - Endpoint inventory

**Consumes.** S2's asset map, the client bundles, the API specification if the target publishes one.
**Produces.** `programmes/<target>/ENDPOINTS.md`: one row per endpoint, and the enumeration list it came from.
**Done when**, per in-scope domain:
- the enumeration list is a file, and every item in it has a source: a specification operation, a crawled route, a
  string in a bundle, an archived URL;
- `recorded / seen = 1`: each item is an `ENDPOINTS.md` row or an exclusion with a reason (static asset, out of scope,
  duplicate of another row);
- each row carries method and path, where it was found, what it takes to call it, what it returns, and the last test with
  its date and status;
- the count is per domain, not per programme, because a programme total hides the domain that was sampled.
**Check.** Take the enumeration list, count the items, count the rows plus the exclusions. The two numbers match, or the
stage is not done. `programmes/superdrug/01-recon/js-endpoints-2026-12-06.md` beside `ASSET-MAP.md` is the standard this
stage is measured against: 351 paths and 413 operations on one asset, with the 238 unreferenced ones named as unproven.
**How.** `_shared/METHOD-LAYER.md` per type: on a spec-first API the specification read is the first hour (W3), on a
wildcard estate the crawl and the bundles are (W1), on distributed code the package is the "domain" and its routes are
the inventory (W4).
**Tools we hold.** The cloud browser for the authenticated crawl and the bundle read, `web_fetch` for public bundles.
**Tools we lack, named.** `katana` for scripted crawling, `Schemathesis` and `RESTler` for turning a specification into
a coverage grid (`_shared/CAPABILITIES.md` section 1 names both as the highest-yield additions and neither is installed).
Until then the inventory is built by hand from the bundle, and the ledger says which domains were read by hand and which
were not read at all.

### S4 - Identity and permission map

**Consumes.** S3's rows, the programme's registration and role rules.
**Produces.** A table of ways in, a count of identities we can hold, and an object model.
**Done when.**
- every way in is a row: password login, SSO or identity provider, API key, token, reset flow, registration, each with
  its test state and date;
- the identities we hold are counted, each with its role name and where the account lives (`_shared/ACCOUNTS.md`, never a
  credential);
- the object model has one row per object type: name, id shape, owner field, the endpoint that returns it, and whether
  two identities can be shown to differ on it. An object type with no owner field carries `no owner field, checked
  <date>`, which is itself a candidate.
**Check.** The identity count and the object-type count are in the ledger. An object type in the API that is missing from
the table means the stage is not done.
**How.** `_shared/METHOD-LAYER.md` section 3 rules 3 and 7: baseline, one mutation, read-back, and the other door at the
lowest role the product has. On W2 the two-account discipline is the whole quarter, so the second identity is not
optional.
**Tools.** The cloud browser with his sessions for the authenticated identities, the vault for the accounts. No gap.

### S5 - The endpoint sweep, connected

**Consumes.** S3's rows, S4's identities.
**Produces.** A result per row per identity, and leads that name the other rows they connect to.
**Done when.**
- every `ENDPOINTS.md` row has a result at every identity we hold, or carries `not tested: <reason>` with a date;
- `tested rows / total rows` is recorded per asset, and that number is the coverage number the ledger carries;
- every observation that could be a defect is a lead with an id, and names the rows it connects to. Two endpoints that
  disagree are one lead, not two;
- no lead is filed from this stage.
**Check.** The coverage number in the ledger, and the leads table: a lead with an empty "connects to" is a note, not a
lead, and a sweep that produces only notes has not been connected.

Before the sweep sends its first request, load `_knowledge/classes/knowledge/INDEX.md`: one row per class, with the
first test, the stack rows that reach it and the paid record, and behind it the eleven class files that carry the falsifier
and the anchored requests. An attempt that names a primitive and no class file is rule 61's loop left open.

**How.** `_shared/METHOD-LAYER.md` section 3 rules 3 and 4, and the class order per type in section 2. Authn and authz
come first on any target that has accounts and objects, because that is where the money is on W2, W3 and W5, and the
cheapest row on W4.
**Tools we hold.** The harness (`zt_gate.py`, `zt_dupe.py`, `zt_prove.py`, `zt_validate.py`) for the proof discipline,
the video harness for visual evidence, the cloud browser for the requests.
**Tools we lack, named.** No stateful API fuzzer is installed, so a sweep over 400 operations is hand work and the ledger
records how many were hand-tested. That is the honest cap, not a reason to sample and call it coverage.

### S6 - The chain

**Consumes.** The leads from S5, the duplicate floor from S1, the proof discipline from `WORKING-STANDARD.md`.
**Produces.** One file per chain in `programmes/<target>/findings/<candidate>/`, and a `DUPECHECK.md` for the chain.
**Done when.**
- the file carries the exact requests in order, with the timestamps and the tag that produced them;
- it names the two observations that disagree. That pair is the finding: two identities, two endpoints, the documented
  behaviour against the observed one, or the code path against the guard. One endpoint returning a field is a lead;
- every step has a read-back or a canary, and there is one control case that must behave correctly;
- the paragraph on what an attacker does not get exists (`WORKING-STANDARD.md` rule 5);
- the `DUPECHECK.md` covers the chain, not only its parts;
- another agent can re-run it cold from the file alone.
**Check.** Hand it to an agent who has not seen the work. If they cannot re-run it, or the "does not get" paragraph is
missing, it is a lead and it stays in S5's table.
**How.** `_knowledge/from-finding-to-paid/` for the report, `_shared/METHOD-LAYER.md` section 3 for the invariants.

## Which stage a finding may be filed from

**A finding is filed from S6, and from nowhere else.** A candidate may be opened at S5; the words of the report are
written at S6 and gated by `from-finding-to-paid/WRITING-THE-REPORT.md`.

**One target at a time, and a target ends one of three ways.** A lane works one target until it is filed, refused or
exhausted, and the index row carries the ending and the one fact that makes it that ending:

- **filed**: the submission, and its queue row.
- **refused**: the rule that refuses it and the message the rule came from, for example rule 55 and Telegram
  `70991793`.
- **exhausted**: the lane's own verdict and its time, for example okx at 15:45 on 2026-12-07.

A target waiting on something is not ended and stays the lane's open target. Its row names the one object or decision it
waits on (one customer field for superdrug F1, content read back from the dialled host for aiven valkey, whose question
it is for gitlab) and the target keeps its stage. "Paused", "parked", "closed" and "waiting on something" appear in no
row, because a reader cannot tell a rule closure from an unfinished target when the word is the same. The queue carries
one active row per lane and `scripts/ahead.py` refuses a second (`submissions/_QUEUE.md`, the `lane` column).

S0, S1, S2, S3 and S4 are **silent**. Nothing is filed from them, and a defect noticed inside them is written as a lead
and waits for the sweep and the chain. Silence also covers the announcement: a lane that comes back with "4,312
subdomains" has reported rung zero of the impact ladder in `playbooks/recon.md` field 9, and a lane that comes back with
a single endpoint returning a field has reported a lead. Both are worth recording in the ledger. Neither is a finding.

Two exceptions, both narrow, both written down in the candidate's own file when they are used:

- **A differential inside S5.** Two identities disagreeing on one endpoint is already the pair S6 asks for, so that
  candidate may be filed from S5 without a second endpoint, provided the read-back and the control case are in the file.
  This is the common shape on W2 and W4.
- **A source-first target.** On W4 and W5 the second observation can be the run on our own install against the code path,
  because there is no live estate to hold two accounts. The run is the read-back, and a candidate with no run stays a
  lead.

## Keeping the stage true

A stage is true only while the count behind it is current, and nothing in the estate recompiles a ledger or re-sets a
stage when a programme's work lands. This step runs in the landing routine, on the commit that touches a programme or its
target file. It sits here rather than in the routine's own file because it decides when a stage is true, and that is what
this file is for.

**Trigger.** Any commit touching `programmes/<target>/**` or `_knowledge/targets/<target>/PIPELINE.md`.

1. Recompile `programmes/<target>/LEDGER.json` with the existing compiler and stamp two fields: `compiled_at`, an ISO
   time plus the tree sha, and `source_commit`. A ledger carrying neither is uncompiled whatever its contents say, and
   its coverage numbers are not quoted.
2. Recompute the stage: the lowest stage in this file whose done-criterion is not met, from the ledger's counts and the
   stage table in the target's `PIPELINE.md`. The stage is computed, not chosen.
3. Where a stage cannot be recomputed because its count is missing (aiven today: `cells: null`, no grid), do not guess
   and do not leave the old stage standing silently. Write one change-log line, `stage unverified: <the missing count>`,
   keep the recorded stage, and name the programme lane that owes the count.
4. Regenerate the target's row in `programmes/_INDEX.md` from the ledger. A hand-typed coverage number in an index row is
   a defect, not a shortcut.
5. The step is done when the gate set returns 0 and three things agree: the `PIPELINE.md` stage line, the ledger's
   counts, and the index row. A disagreement that is not a written line means the step did not run.

## Stop rules that already exist and are not changed here

This file adds no stop rule. The ones in force are copied here so a lane meets them before it needs them:

- `_shared/METHOD-LAYER.md` section 4: the abandon ledger, one row per type, a number and a reopen condition. The
  numbers for the target are copied into its ledger at S0, so that stopping is a decision and not a drift.
- `playbooks/recon.md` field 15: four hours of P1 with no non-public path and no host new since the snapshot, rotate.
- `programmes/DUP-PLAN.md`: no finding reaches a report without a `DUPECHECK` verdict.
- `_knowledge/CONTRACT.md` section 7: nothing is filed with a programme from this repo, and no candidate work before its
  `DUPECHECK.md` exists.
- `_shared/OWNER-RULES.md` rule 60: one target at a time, held for a day or two. Leaving a stage to open another target
  is the error the rule names.

## A stage that does not apply to this type of target

The order is fixed; the budget is the type's. `_shared/METHOD-LAYER.md` section 2 says which phases each of the six types
spends its hours on, and a stage the type genuinely does not have is marked `n/a` in the ledger with the type's own
reason, never left blank and never skipped silently:

- W4, distributed code: S2 has no estate. Its "domain" is the package and the band, and the host list is the census of
  packages in it.
- W6, web3: S2 and S3 collapse into the deployment and contract inventory, and S4 becomes the role and upgrade-authority
  map.

An `n/a` with no reason from that file is a lane deciding its own method, which is what this file exists to stop.

## Authorised programmes only

Nothing in this pipeline assumes an asset that the programme has not authorised. The order is not a licence: S0 is the
stage that establishes what may be touched, and no later stage may reach an asset S0 did not list. A host discovered in S2
that the scope does not name is written down and left alone, and `playbooks/recon.md` field 14 already carries the kill
for it. Where a programme's terms are unclear or in dispute, the target does not leave S0. `okx` is the standing example:
the folder holds working material while the scope record says `blocked_by_program_terms`.

## No report goes to a vendor that has no programme

This is a gate, not advice. A finding may not leave the pipeline as a report unless the thing it is reported to pays
for that component, and "pays" means a bounty programme with a payout behind it. Credit, a publication and an advisory
are not payment.

**Refused at the report stage:**

- A report to a vendor that has no bounty programme. A free plugin with no programme pays in credit and publication
  only, and that is not a route we work.
- A report to a programme whose own terms exclude the component, even when the component's vendor is friendly. That
  refusal is the exclusion's, and this rule does not overrule it.

**What the finding does instead - one of two, and the row says which:**

- **routed** - the component sits inside a programme that pays for it, and the row names that programme. A plugin with
  no vendor programme of its own is routed when it falls inside Wordfence or Patchstack; the vendor's own $0 is not the
  question, the programme's payout is.
- **dropped** - nothing in the estate pays for it. The row says so in those words, and the drop reason is the payment
  route, not the class. A finding dropped this way is not re-run to grow a count.

**The paying routes the estate actually uses.** A record, not a limit: Bugcrowd (Aiven, Mattermost), Zoho, Patchstack
(the WordPress plugin band), OKX. The estate also files to Intigriti (Superdrug - S-011 filed 2026-12-06), HackerOne
(GitLab, Vercel) and Wordfence (whose own programme pays the bounty the plugin band is worked against); they are named
here so this list is not read as a refusal of the routes already in use. A route this list does not name is not refused
by this rule. A route with no payout at all is.

**Where it is checked.** In the queue row, before the state can be `ready`: the row names the programme, and the
programme's own page pays for that component. `$0` in the money cell means one of two different things and the row must
say which - the class pays nothing on a programme that does pay, or there is no programme to report to at all.

## What the intake keeps, and what every lane owes

Three rules the owner set on 2026-12-07 at 15:40, recorded here as gates rather than advice because each one changes what a
lane does before it hunts.

**1. The intake keeps the weak (D-16).** A weak item is not discarded. It is kept and tagged with the reason it is weak in the
same row, and the only thing refused is an item that is unusable. His words: we should not leave out the things that are
not strong if they will help. In the corpus this is a strength field on every row - `strong`, or `weak: <the reason>` - and
an exclusion applies only to an unusable item, never to a merely weak one. A row deleted for weakness cannot be found
again; a row tagged weak can be picked up by the lane that needs it, and the tag is what stops it being mistaken for
coverage.

**2. Entry-point hunting (D-16).** Every lane produces ideas, not only class rows. The example he gave, near-verbatim: company
accounts, Google accounts, employee accounts - entry points nobody is looking at. Each lane owes at least one concrete
item from this axis per working pass, written as a named asset or a named query, never as a category: "the signup form at
<host>", "a query for <this shape>", not "look at identity". An item that names a category is the thing this rule refuses.

**3. One queue, four kinds of source (D-10).** Real disclosure reports, CVEs, vendor blogs and public repos are not separate
pools. They feed the same queue, and an intake path that reads only one of them is reading a quarter of the evidence.
Where a path does that, it is fixed in the same commit that notices it.

**4. A library is not knowledge (D-13).** A library holds material; knowledge is what a lane can act on. The two are
named and kept apart so the difference stays visible: `_knowledge/<stack>/PRIMITIVES.md` and `_knowledge/classes/` hold the
library, and a row becomes knowledge only when it carries the precondition, the result any target has already taken on it,
and the move a lane makes next. A lane that reports a library count as progress is answering the wrong question - the
count is material, and D-15 asks what it pays.

The lane template carries the two fields a lane has to fill: `_knowledge/targets/_TEMPLATE.md` section 6.

## A route closing is not a lead closing (D-18)

His voice note at 15:47, in main's rendering: carry a strong thing to the end, because it may open paths to other bugs;
things close in your face and the work is to continue, not to stop. The rule, as a lane applies it:

1. **A refusal is one path, not the mechanism.** When a lane finds a strong mechanism and one route to it is refused - by
   a clause, a 403, a 401, or a version that patched it - the lane stays on the mechanism and looks for the next route.
   The refusal is recorded as a route tried, never as the mechanism's verdict.
2. **The refusal names the other doors.** A guard that stops one request is a statement about that request's shape. The
   same mechanism through a different caller, endpoint, statement class or role is a new route, and it is the lane's next
   action rather than its conclusion.
3. **A row closes dead only with its refusals listed.** The state cell carries every route tried, in the order tried, each
   with what refused it. The lifecycle lane refuses a `closed` or `dropped` row whose cell names a single refusal and no
   attempt beside it, and a lane that called the mechanism strong does not get to close it on one door.
4. **This does not license grinding.** The rule binds the lane to the mechanism, not to the target. When every route to
   the mechanism is refused and each refusal is named, the mechanism is dead on that programme and the row says so with
   the list. What it forbids is the stop that happens because the first door was shut.

## Discoverability is a severity argument, not a feasibility one

A lead is written off twice as often for the second question as for the first, and the two questions are not the same
one:

1. **What decides whether the test can run** is only what the tester can do with what he holds: two objects of one type
   that he owns, a grant that is his, and a way to read the owner's own state. A test that needs nothing else is
   feasible, whatever is true about how a stranger would find an identifier.
2. **What decides what the finding is worth** is whether a stranger could obtain a foreign identifier and what the
   mutation grants him once he has one. That is the severity argument, it is researched separately, and it is stated in
   its own cell.
3. **Neither question closes the other.** A lane that answers "the ids are not enumerable" has answered the severity
   question and measured nothing. A lane that answers "the mutation landed on my second object" has measured the
   feasibility question and has not shown that anyone else's identifier was obtainable. Both go in the attempt, in
   separate places, and a verdict that folds one into the other is refused.
4. **The stop that looks like a verdict.** When the only thing that stopped a run was "I could not get a foreign id", the
   row is `unmeasured` with that blocker named, and it is neither `negative` nor `infeasible`. A lane that reaches for
   the stronger word is writing a claim it did not measure.
5. **A public handle is a fact about the surface.** Where the platform publishes a handle for the object, a read through
   it is intended behaviour and is not a finding; a write through it still is. That belongs in the attempt before the
   first request, not in the report after the last.

The shape this rule protects is `C72` on the class axis, and the lane that lost a lead to the confusion on 2026-12-10 is
why it is a rule here rather than a note in one target's file.

## An asset is in scope when the programme's own scope text names it

The second time today a row named an asset it did not have. AV-1 was written from the GitHub repository
`github.com/Aiven-Open/mcp-aiven` because the repository was in scope; the programme's own scope list does not carry it, and
AV-EX-07 refuses any domain or property not listed. The row died on the asset alone, before its mechanism was read.

The rule: **before a row names an asset, the asset appears in the programme's own scope text, quoted, with the fetch
date.** A repository in scope is not the product it ships. A documentation page is not the asset. A host we reached is
not a host the scope names. Where the scope is a list of repositories and the finding is in the deployed service, the row
names the service only if the scope names the service.

## The verb comes from the code, not the brief

**Ruling by main, not the owner**: his message of 2026-12-08 10:45, after the Pour Vous run. It carries no D-number,
because that namespace is the owner's and this is main's line.

1. **A verb is a fact about the caller, and the caller is in the bundle.** Before an endpoint is written off as absent,
   the verb comes from the code that calls it - the `/_nuxt/` bundle, the JS chunk, the client library - not from a brief,
   not from the pattern the last target used, and not from a probe that guessed. On 2026-12-08 a bare `GET /api/vm/u` on
   Pour Vous 404s while `POST` on the same path answers, so a lane that tried GET first would have recorded "the endpoint
   does not exist" about a live endpoint and closed a row on it. That false negative is worse than an untested row,
   because the row then reads measured.
2. **On an R8-built Android client the annotation is renamed and the literal is not.** R8 renames `retrofit2.http.GET`
   and the service interfaces, so the verb comes from Retrofit's `RequestFactory` instanceof chain, which still holds the
   literal strings, and the path comes from the same place. A lane that reads the annotations, finds them renamed and
   reports "obfuscated, 0 routes" produces a false negative on an entire programme. That is how this estate recovered
   158 routes from the Perfume Shop's release APK on 2026-12-08 (`programmes/theperfumeshop/01-recon/app-routes-2026-12-08.tsv`).
3. **Every content API gets one question: does the next revision exist?** Before a lane spends a day on a CMS or a content
   API, ask it once - can an anonymous caller name a revision above the published one, and what comes back. On Pour Vous
   the answer is no, and it is measured: published revisions only, the space ascends to the current published version and
   stops (row 6 of `programmes/iciparisxl/LIFECYCLE.md`).
4. **The question is about a version counter, and it does not travel to every CMS.** It applies where an API exposes a
   revision selector a caller can turn. It does not apply to the hybris OCC contract: `/cms/sitepages`
   (`programmes/superdrug/tools/occ-paths.txt` line 10, per-user form at line 166) is a public page list with no version
   parameter, so no row is opened for this question on the hybris brands. A lane already in that contract for another
   reason notes what the CMS paths do and moves on. That correction is main's, 2026-12-08 10:48, after this section first
   carried the opposite reading.

## A route list without its base path is a false negative waiting

**Written at main's direction, 2026-12-08 12:22**, after the Perfume Shop's 158-route list was fired for the first time.
No D-number: that namespace is the owner's.

1. **A path from a client's interface is relative to the client's base URL, and the list usually omits it.** The Perfume
   Shop's list carried `cms/pages`; the base path is `/api/v2/tpsgb/`, and the bare path answered `404 Not found` while
   `/api/v2/tpsgb/cms/pages` answered `200` with the CMS page JSON. A lane that fires the first route as written records
   "the endpoint does not exist" about a live endpoint, and every later reader inherits it. Before a route list is fired,
   the base path is found and written at the top of the list.
2. **A host's default 404 is not a verdict on a path.** The same host answered the identical 9-byte `Not found` for `/`,
   for the bare path, for an absent path and for two wrong prefixes. Five controls in one batch are what turn "it 404s"
   into "this host 404s everything that is not under the right prefix", and only the second is evidence. The control set
   to keep: the bare path, an absent path, a wrong prefix, the root, and the correct prefixed path.
3. **The evidence belongs in the row, not in a memory.** The row carries the status code, the byte length, the content
   type and the identifiers the body returned, so the next lane can tell a 200 with content from a 200 with a stub.

## A refusal names its layer

**Written at main's direction, 2026-12-08 10:56**, after a cross-brand attempt died at the edge. No D-number: that
namespace is the owner's.

A `403` is not a fact until it says who sent it. The edge and the application refuse with the same status code and
opposite meanings, and a row that records only the number is not evidence:

- **The edge.** `AkamaiGHost` in the body or the server header, `_abck` and `bm_sz` cookies, a `1006` close, a bare
  `Access Denied` page. The request never reached the application, so the application never decided anything. The TPS app
  and `api.superdrug.com` both answer this way to a plain client that carries no `x-acf-sensor-data` sensor header.
- **The application.** A JSON error with its own type - `AccessDeniedError`, `InsufficientAuthenticationError` - which is
  an authorization decision the application made and evaluated.

**And the edge reads the User-Agent, so a UA that claims to be a browser without a browser behind it is refused while a
tool's own UA passes - on that host.** (Per-host, not estate-wide: Superdrug row 35's CDP arms put the marker on a real
Chrome UA and were accepted by `api.superdrug.com`, because there a browser was behind the string and the full header
set travelled with it. The rule is that the UA must describe the client that is actually there; the TPS reading and the
Superdrug reading are the same rule with different clients.) Measured 2026-12-08 12:22 on `app.theperfumeshop.com`, four arms, one request each, spaced a
second, all on the same path with the programme's attribution header: a UA of `curl/8.5.0` carrying the programme's
required marker answered `200`, `curl/8.5.0` alone answered `200`, and both a bare tool UA carrying the marker and a
`Mozilla/5.0 ... Chrome/131 ...` UA carrying it were refused `403` with a 414-byte `Access Denied` page. So the marker is
not what the edge blocks. **A programme's UA rule is met by putting its marker on the tool's own UA, never by pasting it
onto a browser string.** What a browser can carry is narrower, and it is not nothing: a page-context `fetch` cannot set
`User-Agent` - it is a forbidden header - so a lane working inside a page cannot meet the rule; a browser context
created with the programme's UA can, and a session whose context UA was left at the default cannot. No recorded lane
says which way its context was created, so a page-context row is **not recorded as compliant**, not proven
non-compliant. The per-programme answer is `_shared/UA-ATTRIBUTION.md`: two programmes in the estate state a UA rule,
and traffic recorded against both of them missed it.

**And a preflight answer is not an application answer.** A cross-origin arm can return a status that belongs to the
`OPTIONS` preflight rather than to the request, and a fetch that died client-side reports nothing at all. Measured
2026-12-08 12:45 on `api.superdrug.com`: a cross-origin arm read `200` on a form-validation path and the `200` was the
preflight; the POST never left and the body was never readable. **A cross-origin arm without a same-origin control
manufactures a 200**, and that one nearly went into a row. Read the response type, and settle any cross-origin status
against a same-origin control in the same session before it is recorded.

So the rule, and it is checkable by eye in a row: **a refusal row names the layer, and a refusal that never reached the
application is a transport gap.** `403 AkamaiGHost` closes nothing: it is `OPEN-BLOCKED` on the transport, opening when a
client carries the sensor header or the work moves into a browser session. The control that separates the two layers is
the same client, in the same minute, reaching a known-good path on the same host. **A refusal that names no cause of its
own is recorded with what it ruled out and nothing more.** Measured 2026-12-08 12:29 on
`api.superdrug.com/authorizationserver/oauth/token`: the same client, meeting the UA rule in full, still answered `403`
with a 410-byte `Access Denied` page, so on that host the UA is ruled out and the refusal is the edge's client scoring.
See `programmes/theperfumeshop/LIFECYCLE.md` row 6.

## A stated user-agent rule binds the client we create

Ruling by main, not the owner (his message, 2026-12-08 12:33), after the estate audit in
`_shared/UA-ATTRIBUTION.md`. Two programmes in the estate state a UA rule - Superdrug and Doctolib - and both bind the
client, not the row.

1. **Where a programme states a user-agent rule, every browser context we create carries that UA in the programme's own
   wording.** No more page-context work against a UA rule. Where the surface genuinely cannot set it, the row says "not
   recorded as compliant" and nothing stronger.
2. **A rule that has no traffic yet is written where the first lane will read it.** Doctolib states its own rule and has
   no traffic recorded: its `READINESS.md` and `STATE.md` now carry `BugBounty/42 (YWH)` and the context requirement, and
   the compiled `LANE-BRIEF.md` carries the same line under "Rules the previous lane set".

**Nothing is retrofitted.** Browser-lane rows already measured stay as recorded, with the UA line honest about what was
carried; no existing work is redone and no request is fired to close the gap after the fact. The estate-wide question is
main's to take to the owner.

## The three rules from the submission ledger

Ruling by main, not the owner (his message, 2026-12-08 17:26), written from
`_knowledge/economics/LEDGER-2026-12-08.md`. They bind from 2026-12-09 and they bind lanes, not rows: a lane that
wants to work outside one brings it to main with the effect the programme did not anticipate, and the answer is recorded
here rather than argued in a chat.

**R1. A programme's answer is not evidence of itself.** A row may say a programme answered only if the answer was read
behind the session it arrived in: a mail id, a portal reference, or a path that holds the transcript. Otherwise the row's
status reads "claimed, not verified", and it is counted with the unread, never with the answered. *Evidence:* S-013,
S-014 and S-015 stood in the register for months as out-of-scope and informative with no verdict text behind any of them,
and the ledger had to split them out before it could count honestly. *Enforcement:* the three rows now say it, and the
mechanical check is owed on `submissions/_SUBMITTED.md` - a verdict word in the answer column with no mail id, portal
reference or verified path refuses the row. That is the first change for the next lane that owns the register.

**R2. Before a report, search the programme's own resolved reports on that asset.** A web search is the second gate, not
the first: it cannot see what the programme has already paid for, because most programmes disclose nothing. The duplicate
check names the programme's own resolved or disclosed list that was read, with a date, or says there is none and what
that absence means for the risk. *Evidence:* three OKX reports covered two functions and each was a duplicate of a
different earlier report (S-016, S-017, S-018), and the Playbooks class we filed twice is now covered by a known
`getStatusUpdates` IDOR at the same programme (S-001, S-006). *Enforcement:* the duplicate check carries the source and
its read date, and "the disclosed set is invisible" is written as a risk rather than as a pass.

**R3. The class filter.** No significance-graded single-record disclosure, and nothing on an object the actor can
already see. What survives has to be a mechanism where "that is configuration" or "that is intended" cannot be the
answer: a credential or a payment instrument in the hands of someone who should not hold it, or a trust boundary crossed
by a principal outside it. *Evidence:* fourteen verified adverse answers and zero paid, and the two families in the ledger
- access control on an object the actor can already see, and single-record disclosure graded by a significance rule.
*Enforcement:* a candidate that fails the filter is written into the programme's `DO-NOT-REDO.md` with the reason, so the
next lane meets the decision instead of the idea.

## What this file does not do

- It does not say how to do any stage. Those files are in the table at the top.
- It does not price anything. `_shared/MONEY-MAP.md` and `_knowledge/economics/` do that.
- It does not replace the coverage grid. Where a programme already has a `LEDGER.json` with cells, that grid is the S5
  number and this file reads it rather than counting again.
- It does not decide a target's fate. That is the owner's, and `programmes/_INDEX.md` records whose move it is.

Written 2026-12-07 by the method lane. Version 1.0.
Version 1.1, 2026-12-07: the payment-route gate added at the owner's direction (his message, 15:35), written by the lifecycle lane while the method lane held no live target. The method lane keeps the file.
Version 1.2, 2026-12-07: the route-closing rule added as D-18 at the owner's direction (his voice note, 15:47), written by the lifecycle lane.
Version 1.3, 2026-12-07: the scope-text rule added after AV-1 died on its asset line (main's instruction, 15:48).
Version 1.4, 2026-12-08: the verb-from-the-code rule and the revision question added at main's direction (his message, 10:45), written by the lifecycle lane. The method lane keeps the file.
Version 1.5, 2026-12-08: the revision question's scope corrected - it does not transfer to the hybris OCC contract, where /cms/sitepages has no version parameter (main's correction, 10:48).
Version 1.6, 2026-12-08: the R8/Retrofit point added to the verb rule, from the Perfume Shop app read (main's report, 10:49).
Version 1.7, 2026-12-08: the refusal-names-its-layer rule added at main's direction (his message, 10:56), after the TPS credential died at Akamai on a sibling brand.
Version 1.8, 2026-12-08: the base-path rule and the edge's UA reading added at main's direction (his message, 12:22), from the first firing of the Perfume Shop route list.
Version 1.9, 2026-12-08: the UA sentence corrected - a page-context fetch cannot set `User-Agent`, a browser context created with the programme's UA can - and the rule that a cause-free refusal records what it ruled out, both from the estate audit (`_shared/UA-ATTRIBUTION.md`) and the api.superdrug.com arm (main's instruction, 12:24:32).
Version 1.10, 2026-12-08: the two standing UA rules added - the context carries the programme's UA, and a rule with no traffic is written where the first lane reads it (main's ruling, 12:33). Doctolib's brief now carries its own.
Version 1.11, 2026-12-08: the preflight rule added - a preflight answer is not an application answer, and a cross-origin arm without a same-origin control manufactures a 200 (main's instruction, 12:51, from the near-miss on the Superdrug form-validation path).
Version 1.12, 2026-12-08: the three rules from the submission ledger - the answer is not evidence of itself, the programme's own resolved reports come before a web search, and the class filter (main's instruction, 17:26, written by the lifecycle lane from `_knowledge/economics/LEDGER-2026-12-08.md`).
Version 1.13, 2026-12-10: the rule's proof added to the control section - a seeded case proves a fix only when it fails with the fix reverted, from the two cases in the wiring gate's prove run that passed while the defect was still present (main's instruction, 04:11, written by the knowledge lane).
