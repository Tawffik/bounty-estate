# SCOPE-READING - how to read a programme's scope page, and what S0 has to record

**Why this file exists.** S0's gate is not "the page was read". It is a set of things that must be written down, and
every one of them has been the reason a lane worked something it could not file: a second-hand scope list, a wildcard
assumed rather than answered, an exclusion clause nobody copied. This is the reading order that produces the S0
record. It is knowledge, not procedure: it says what to look for and why each item decides something.

Source of the stage: `BUG-BOUNTY-PLAN-2026-12-11.md` S0, `_knowledge/METHOD.md` S0. Source of the exclusions across
programmes: `_knowledge/EXCLUSIONS-AUDIT.md`. Where two sources disagree: `_knowledge/SCOPE-DISAGREEMENTS-2026-12-10.md`.

## 1. Read the page the programme publishes, and only that page

The authority is the programme's own page, read today, with its URL and date written down. Not an aggregator, not a
directory, not a previous lane's summary, not a cached copy in this repo. Two failures in the record are exactly this:

- **`okx`** sat in the repo with a scope copied from a second-hand list, and its own terms record
  `blocked_by_program_terms`. The list was right about the hosts and wrong about permission.
- **Riot Games** publishes its scope as prose and then says the list lives on a private HackerOne programme. A record
  built from that page can carry the prose and nothing else; writing a host from memory of the HackerOne page would be
  inventing the only field that matters.

When the page cannot be read (a login, a JS-only table, a 404), the S0 record says **unread and why**. That is a valid
S0 outcome. A filled-in guess is not.

## 2. The two quotes

Every S0 record carries two quotations, each with the sentence's date:

1. **What is in scope**, in the programme's words. If it is a wildcard, the wildcard and the sentence that authorises
   it, verbatim. If it is a list, the list.
2. **What is excluded**, in the programme's words. This is the one that pays: the exclusion list is the real scope
   document, because it is written by the party who knows what they do not want tested.

An in-scope asset with no authorising sentence beside it means S0 is not done. That is the gate, and it is deliberately
mechanical: a reader can count the quotes and count the assets.

## 3. The wildcard question, answered in one word

`wildcard` or `named list`. One word, not a paragraph, because it decides how every later host is judged:

- **wildcard** - any host under the named domain is in scope unless excluded, so a host discovered in S2 is judged by
  the exclusion list alone.
- **named list** - a host not written on the page is out, however obviously it belongs to the company. `docs.gitlab.com`
  and `us-federal-gitlab.com` are the standing example: the first is a real host, the second is a real host, and neither
  is on the page.

Getting this wrong widens scope silently, which is the one thing no later stage can repair.

## 4. The programme's type, W1-W6, with the six answers

The type decides what the target even is, and therefore what S2 enumerates. The six answers are in
`_shared/METHOD-LAYER.md` section 2; `_knowledge/targets/<slug>/PIPELINE.md` records the type for each programme.
A programme with no type is a programme whose S2 has no shape.

## 5. The abandon numbers

Copy them in: the payout floor, the minimum severity that pays, the response-time promise, the eligibility bar that
disqualifies (country, age, account type, signal). They are not decoration. They are the numbers that let a lane stop
at S2 instead of spending a week on a programme that pays nothing for what it can find - and the plan's S0 gate asks
for them copied, not summarised.

## 6. What the record holds when S0 is done

- `programmes/<slug>/scope.md` - the two quotes, the wildcard answer, the type, the abandon numbers, the channel.
- `programmes/<slug>/scope.json` - the same as data, in the schema `scripts/scope_build.py` reads: `in_scope_hosts`,
  `out_of_scope_hosts`, `in_scope_text`, `assets`, `authorisation_reference` and its kind, `host_coverage`.
- The authority follows from the record: `scope/authoritative_scope.yaml` in `BugBountyCI` is generated from
  `programmes/*/scope.json` plus `scope/approvals.yaml`. A host in a record is not a permission; `approved: true` is.

## 7. The one line for the lane

> If the page does not say it, the record says "unread", and no lane sends a request on the strength of a sentence
> nobody can find on the programme's own page today.
