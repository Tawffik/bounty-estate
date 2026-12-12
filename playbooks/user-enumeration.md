---
name: user-enumeration
description: Use when a flow answers differently for an identifier that exists and one that does not - registration, login, password reset, invitation, search-by-email - and the question is whether the difference is stable enough to read. The finding is a caller learning which accounts exist, measured against the flow's own noise.
triggers: [user enumeration, email enumeration, account enumeration, forgot password different response, registration says email taken, username exists, timing difference login, distinct error messages]
class: [axis gap: information disclosure; CWE-204 and CWE-203 nearest]
owner: AT-06 class knowledge
used-by: web-front, api
feeds: [playbooks/password-reset-logic.md, playbooks/api-over-serialization.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/recon-js-and-params.md]
---

# user-enumeration

Two code paths answer a question about an account: the account exists, or it does not. If the two answers can be told apart
by the caller, the flow is an oracle, and every later attack - credential stuffing, targeted phishing, a reset-token race -
starts from a list the oracle produced. This file is about measuring that difference honestly, because the honest
measurement is smaller than most reports claim.

## WHEN TO USE

- A flow takes an identifier and answers: forgot password, sign-up, sign-in, invitation, "resend verification", a
  newsletter form, an API that accepts an email or a username as a parameter.
- The flow has two visibly different failure messages: "no account with that email" against "we sent you a link".
- The flow answers in the same words but the status code, the response length, or the latency differs.
- A search, autocomplete or mention endpoint returns accounts by prefix, which is enumeration by another route.
- The programme's policy explicitly names user enumeration as in scope, or explicitly excludes it. Read this first; on many
  programmes enumeration is Informative by policy and the only thing worth writing is the flow that leads somewhere.

## THE PRIMITIVE

The primitive is **a comparison the server performs on a value the caller controls, whose two outcomes are distinguishable
in the response**. That is all it is. The distinguishing channel can be the body text, the status code, the length, a
header, a timing difference, a rate limit applied to one branch and not the other, or a side effect the caller can observe
(such as a mail arriving or not).

Two consequences shape the test. First, the oracle is only as good as its noise: a 40 ms difference on a single request is
not a measurement, and the same difference reproduced five times with the bands separated is. Second, the value the
attacker gains is proportional to what the list is worth - a list of valid addresses on a consumer service is worth
something, a list of valid employee ids on an internal portal is worth more - and the report has to say which one it
established.

## THE REAL CASE

**HackerOne #1166054, UPchieve, submitted 2021-04-15, resolved high, "User enumeration through forget password".** The
reporter's steps: open the forgot-password flow, submit an address that is not registered, intercept the request, and read
the response. The server answered `HTTP/1.1 500 Internal Server Error` with the body `{"err":"No account with that id
found."}` for an unknown address, where a registered address took the normal path. The report's own remediation line is the
correct one and worth quoting because it is the shape of every fix: the flow should say "if that mail address exists in our
system, then we will send a password reset link", and nothing else. Read at https://hackerone.com/reports/1166054

The measurement in that record is a **status code plus a message**, not a timing. That is the cheap version of this class
and the one a lane should reach for first, because it needs no statistics: the two branches differ in a field that is
either equal or not.

**HackerOne #203614, Phabricator, submitted 2017-02-05, closed Informative, "Enumerating emails through Forgot Password
form".** Same oracle, different outcome: on a typical local installation the form answers "There is no account associated
with that email address." The reporter noted that recaptcha exists on the login form but is disabled by default, and the
report was closed Informative. Read at https://hackerone.com/reports/203614

The pair is the file's spine. Two reports, the same technical condition, opposite outcomes, and the difference is not the
defect: it is whether the programme treats the oracle as a vulnerability. A lane that files the second kind as a finding
because the first kind was paid is wasting the programme's attention, and a lane that drops the first kind because the
second was Informative is leaving money on the table. The file's job is to make the measurement right so the severity
argument can be made on facts, and to put the policy question where it belongs: before the request.

## THE TEST

**Before the first request, read the programme's stance.** Scope pages and disclosure policy sometimes name enumeration
explicitly, in either direction. Write the stance into the artifact; if it is excluded, the correct outcome is a clean
negative with the policy line quoted, not a suppressed finding.

1. **Pick the flow with the shortest path to a comparison.** Forgot password and sign-up are usually unauthenticated and
   rate-limited least; a search endpoint that returns accounts by prefix is stronger when it exists, because it needs no
   address list to start from.
2. **Prepare two identifiers you own.** One that is definitely registered - your own account on the programme, created for
   the test - and one that is definitely not, using a local part at a domain you control, or a random local part at the
   programme's own domain only if the programme allows it. Never test with an address belonging to anyone else; that is
   both a privacy problem and, on some programmes, a policy violation in itself.
3. **Record the whole response, not the sentence.** Status code, the exact body, the body's length, every response header
   that could differ (rate-limit headers, `Set-Cookie`, `Retry-After`), and the wall-clock time from send to first byte.
   One line per request in the artifact's table.
4. **Repeat until the noise is known.** Three requests per identifier, interleaved rather than grouped, so a cache or a
   rate limiter does not explain the result. The band is the spread within one identifier's repeats; the difference is
   the gap between the two bands. If the gap does not exceed the band, nothing has been measured, whatever the means say.
5. **The control that rules out the boring explanation.** Send the *same* identifier twice in a row and confirm the two
   responses are identical. Then send a malformed identifier (not an address at all) and record where it lands - a
   validation error, not an account answer. A flow that answers the malformed value with the "no account" message is
   answering everything with that message, and the oracle is the absence of an answer, not its content.
6. **State what the list is worth.** One line: what a valid-address list lets the holder do next on this specific
   programme - credential stuffing against this login, phishing with the brand, a reset race, nothing at all. That line is
   the severity argument, and where the honest answer is "nothing at all", it says so.

**Three outcomes, and the skill uses these three words.** **Closed** means one field differs between the two identifiers
beyond the noise band, with the same-identifier control identical and the malformed-value control landing elsewhere.
**Clean negative** means the two identifiers are indistinguishable in every field recorded, or the flow answers everything
with one message. **Unmeasured, blocker named** means a captcha, a rate limiter or a second factor stopped the repeats
before the band could be established, and the blocker is written down.

**Artifact the attempt carries.** The flow and its endpoint, the two identifiers with their provenance (yours, created for
this test), the per-request table with status, body, length, differing headers and latency, the noise band and the gap, the
two controls' results, the programme's stance quoted, and the one line saying what a valid list is worth here.

**Stop condition.** One field, differing beyond the noise band, on one flow, with both controls recorded. No request
against an address you do not control, no password attempt against any account, and no list of addresses produced beyond
the two the test needs.

## THE CONTROL

- **The same identifier twice.** The control that rules out caching and rate limiting: identical responses mean the flow is
  deterministic for one input, which is the precondition for comparing two.
- **The malformed identifier.** A value that cannot be an account, sent through the same flow. If it produces the
  "no account" answer, that answer is the flow's default and not an oracle.
- **The noise band.** Three interleaved repeats per identifier. This is the control for the timing variant of the class and
  the reason most timing claims in this class are wrong.
- **The policy line.** Not a control on the measurement, a control on the report: the programme's own stance, quoted.

## FALSE POSITIVES

- **A difference that is inside the noise band**, reported as a timing oracle. The most common defect in this class by a
  wide margin.
- **A flow that answers "we sent you a link" for both**, which is the correct behaviour and the fix. Filed constantly as a
  finding because the reporter tested only one address.
- **A registration form that says the address is taken**, which is usually a deliberate product decision with a documented
  trade-off. It is a finding only where the programme says it is, and the artifact quotes the stance.
- **A sign-in flow whose error is deliberately generic but whose response length differs by one byte** because of a
  timestamp in the body. Read the body diff before calling it a channel.
- **An address list obtained from a data breach or a public source**, tested for membership and reported as enumeration.
  The oracle was never needed; the finding is the breach, not the flow.
- **An authenticated search that returns colleagues' names on an internal tool**, where that is the tool's function. Read
  the intended audience before writing the report.

## WHAT IT PAYS

Enumeration on its own pays little and is closed Informative often. It pays as a step: the list feeds credential stuffing
(the login is the next file, `playbooks/password-reset-logic.md` is the reset variant), targeted phishing with the brand,
or a reset-token race where the attacker needs a valid address to start. It pays more where the identifier is not an email
but an employee id, a customer number or an internal username, because the list is smaller, more valuable, and not
publicly guessable. Where the flow that leaks the list is also the flow that issues reset tokens, the two findings are one
report with two halves, and that is usually the strongest shape available in this class.

## BENCHMARK

Accepted:

- The endpoint, the two identifiers and their provenance, and the field that differed, named exactly.
- The noise band and the gap, with the repeats shown.
- Both controls: same identifier twice, and a malformed value.
- The programme's stance on enumeration, quoted, and the value of the list on this programme stated in one line.

Rejected:

- A timing claim from a single request per branch.
- A screenshot of two error messages with no repeats and no band.
- A test run against an address the reporter does not control.
- A finding on a flow that answers both branches identically.
- A report whose only impact is "an attacker could enumerate users" with no next step on this programme.
- A severity argued from the size of the user base rather than from what the list enables.

**Primitive gap, for the knowledge layer.** The axis has no row for a comparison whose two outcomes are distinguishable by
the caller; it covers injection, transport and object-level authorization, not response differentials as such. This file's
class is therefore an axis gap, flagged here for the knowledge layer to decide whether differential answering belongs on
the axis.

## SOURCES

- [S1] https://hackerone.com/reports/1166054 - UPchieve, 2021-04-15: the forgot-password flow answering a 500 with
  `{"err":"No account with that id found."}` for an unregistered address, resolved high, with the uniform-message
  remediation quoted in the report. Read 2026-12-10.
- [S2] https://hackerone.com/reports/203614 - Phabricator, 2017-02-05: the same oracle on a default installation, closed
  Informative, cited as the programme-stance half of the pair. Read 2026-12-10.
- [S3] https://hackerone.com/reports/143291 - Uber, 2016-06-06: a reset flow that answers identically for both branches,
  closed Informative, cited for the clean-negative shape rather than as a case. Read 2026-12-10.
