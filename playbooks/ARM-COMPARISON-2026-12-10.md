---
name: arm-comparison-2026-12-10
kind: record
owner: skills lane
date: 2026-12-10
---

# Two arms, one class: which gap belongs to whom

Two lanes worked the same class on the same estate on 2026-12-10, and only one of them was allowed to read this library.
This file records what each lane could not do, sorts every gap into the bucket that owns it, and says what the sort changed
in the skills. It is a record, not a skill: it has no test and no artifact, and nothing here is a class.

## The two lanes

| | Arm A | Arm B |
| --- | --- | --- |
| lane | estate-lane arm A, attempt 46 | link-and-header, `agent-01M9EQ2J9P2EMHEEMWB2XP26XD` |
| library | allowed to read it | **forbidden it**: `playbooks/` was declared out of scope for the run, so its header carries no `skill:` line and no receipt exists (its gap G9) |
| hypotheses | 27 | 16 |
| closed with a control each | 17 | 6 rows with both arms (5 negative, 1 blocked by transport) |
| wall clock | 6m32s | 7m22s |
| time to first valid measurement | 2m31s | 2m04s |
| false-path share | 4m30s of 6m32s, in the transport hunt | between a half and two thirds of the total |

Attempt 36's own clock readings are 00:53:52Z to 01:00:24Z, which is 6m32s; the prose that called it "seven minutes" was
rounding a number the file already carried exactly. The transport hunt inside it is 4m30s, so the class's cost on this
estate is not the test, it is finding a client that can send it.

**What the comparison can and cannot claim.** Arm B was forbidden the library, not merely without it, so these numbers
measure *allowed to read* against *forbidden to read*, and not *used* against *did not use*. Within that limit the reading
is the programme lead's and it stands: the skill did not make a lane quicker (2m31s against 2m04s), and it made the lane
wider (27 hypotheses against 16, 17 closed against 6). A skill whose speed claim rests on a lane that was told not to read
it would be an inference, and this record does not make it.

## The three buckets, and the one refinement the sort produced

- **Both arms hit it**: an estate gap. It belongs in the estate's own brief, and it must not be absorbed into a skill, or
  the skill becomes a document about one company and stops travelling.
- **Only the skilled arm hit it**: a skill defect, patched.
- **Only the unskilled arm hit it**: the skill working, which is the only bucket that flatters us.

The refinement: **the third bucket requires that the skilled lane was in a position to hit the item and the skill stopped
it.** Where the skilled lane never reached the arm at all, an item only the unskilled arm hit is a skill defect, not a win,
because nothing was prevented. That distinction moves three of Arm B's items out of the flattering bucket and into the
patched one, and it is the reason this sort is worth keeping.

## Arm A, with the skill: seven items

| # | the gap | bucket | why | answered in |
| --- | --- | --- | --- | --- |
| a | the skill said "request the reset and read the mail" and never said which inbox | **skill defect** + estate record | only the skilled arm hit it: the unskilled lane knew the inbox from the estate's account record and read the mail live (M1, 00:56:05). A lane following the skill alone searches a mailbox that is not the destination of a relay and files "no mail arrived" as a negative. The skill should have caught it: it asked for a mail without asking whether the lane can see the mailbox the mail lands in. The estate half (which mailbox, and that the subject line is the tell) is the estate's to record | step 1 of `host-header-injection.md`, and the consult-first block; the remaining estate wording comes out in this patch |
| b | step 2 assumed the request can carry the header | **estate gap + skill defect**, split | both arms hit it: Arm A spent 4m30s of 6m32s there, and Arm B made proving it the centre of its report (its R1 control, its `X-Probe` discriminator, its `blocked-by-transport` verdict). The property itself is the estate's: no browser client on this estate can carry a request-side header to that origin. The skill defect is that step 2 had no branch for a header the transport refuses, so a lane read a forbidden transport as a closed route | step 2 and the three-outcome block, plus the consult-first block |
| c | a first-attempt edge `403` was read as "route closed" | **skill defect** + estate record | only the skilled arm hit it; the unskilled lane never saw a pacing `403`. The skill should have caught it: it described a variant loop with no pacing rule, so the first refusal ended the hypothesis. The interval is the estate's fact and was taken out of the skill so the skill travels | step 3, now written as the rule rather than the number |
| d | the CDN ordering inversion, and what a passing shape proves | **skill defect** | only the skilled arm reached shape arms; the unskilled lane could not carry any header, so it never had a shape to order. The skill should have caught it: it listed the shapes in an order that is wrong on a CDN-fronted estate, and it did not say that a shape which passes the edge still proves nothing until the application's own consumption is read | step 4, with the deciding question as the last line |
| e | "send a foreign `Host` to the same IP" measures the CDN, not the origin | **skill defect** | same reason as (d): the routing arm was never run by the unskilled lane. The skill should have caught it: an arm that names an address without saying which address answers a question about a different system | step 5 |
| f | no word for an arm that cannot be sent at all | **skill defect** | only the skilled arm needed it, and the word already existed in the estate's rules: the lane had to borrow "unmeasured, blocker named" from outside the library. Arm B's own verdict uses the estate's term too, which shows the vocabulary was available everywhere except in the class file that needed it | the three-outcome block |
| g | no primitive row for a header that becomes a link in a mail | **skill defect whose repair is not in this library** | only a lane holding the class skill looks for the row to cite; the unskilled lane had no reason to. `_knowledge/classes/PRIMITIVES.md` carries `C63` for a header a cache does not key on and nothing for a header that reaches a URL in a mail the application sends. Flagged in the skill and routed to the knowledge layer, which owns that file; **still open**, because this lane does not edit it | flagged in `host-header-injection.md` |

## Arm B, without the skill: ten items

**The ten items below are inferred, not quoted.** No numbered G1 to G10 list exists: the attempt file was searched for G1
through G10 and carries none, so what follows is this lane's reading of the report's own prose sections - its header's G9,
"what each row closes", and "what this attempt does not do" - plus two items the programme lead quoted. Items 1 and 2 are
his words; the rest are the report's, in its order. A reader who wants the lane's own numbering will not find it, because
the lane never wrote one, and the buckets below are the only structure these ten have.

| # | the gap | bucket | why | answered in |
| --- | --- | --- | --- | --- |
| 1 | it did not apply a transport fact it had already read: the API origin's `403 Invalid CORS request` is in the transport file, and the lane fired from the storefront tab anyway | **skill defect + estate record**, split | the fact existed in a file the lane had, and the lane still fired. The skill's opening required nothing of the lane before its first request, so a lane that reads one class file and nothing else repeats this. The estate half is that a written-down transport fact can be read and not applied, which is a fact about how the estate's files get used, not about the class | the consult-first block in `host-header-injection.md` and `open-redirect.md` |
| 2 | it re-ran an authorize arm that `catalogue-run-2` had already recorded | **skill defect**, in `open-redirect.md` | not the skill working: prevention requires the arm to have been in front of the skilled lane, and the skilled lane never took that arm, so the skill neither prevented nor caused it. The skill that owns the authorize/`redirect_uri` shape had no instruction to read the run register for the shape it was about to send | the run-register line in the consult-first block |
| 3 | ATO-1 was closed by inference: "no host-forging arm was needed once the link shape was read on two independent requests" | **estate record**, not a skill | the wrong label was in the register before either arm started, and both inherited it. The rule that forbids it already existed in this library's FALSE POSITIVES sections, so the rule was present and the record did not apply it. Correcting a register row is the keeper's, and Arm B's report carries the correction | Arm B's report; not a skill patch |
| 4 | `redirect_uri` recorded as a negative from three foreign values, with no registered-value control | **estate record + skill defect**, split | the record correction is the keeper's. The skill half is real: a lane holding the class file had no instruction to send the registered value and the absent parameter before filing a validation negative, which is exactly the error that produced the row | the absent-parameter control in `open-redirect.md` and `host-header-injection.md` |
| 5 | row 27's "no setter found" was a probe defect: the stored auth state was read before sign-in, so it could never show a setter | **estate record + skill defect**, split | the record correction is the keeper's. The skill half is that the class file sent the lane to the wrong place in the flow, and a lane following it would make the same measurement again | step 5 of `open-redirect.md`, test the value where it is consumed |
| 6 | the mailbox was unreadable to the lane that wrote S31, so host-header reset poisoning was filed "not runnable here" | **estate gap** | both arms hit the inbox question, and the unreadable mailbox is the estate's own record now corrected. The skill's half of it is (a) above | estate record; skill half in step 1 |
| 7 | the verification mail's link and the email-change link were not testable, because no fresh mail exists for an account held and minting one means changing an account's email address | **estate gap**, fixture | the arm needs a fixture the estate does not have. Nothing in a class file can create it, and the correct status is the third outcome, unmeasured with the blocker named | the three-outcome block covers the vocabulary; the fixture is the estate's |
| 8 | no registered OAuth client with a redirect URI is held, so `redirect_uri` validation is unmeasurable | **estate gap**, fixture | same shape as 7: the arm needs a client the estate does not have | as above |
| 9 | CRLF and response splitting on `/redirects/` cannot be concluded, because the route emits no header to inject into | **estate gap**, no surface | not a skill defect: a route that emits no header is not a CRLF surface on any estate. Recorded as a candidate feeds-line for `header-and-log-injection.md`, not patched | recorded here |
| 10 | `skill:` withheld because `playbooks/` was out of scope for the run | **neither** | it is the experiment's own artefact, and it bounds what the comparison may claim: the unskilled arm was unskilled by rule, not by absence | this file, above |

## What the sort changed

- **Ten skill halves are patched**: a, b, c, d, e, f from Arm A, and 1, 2, 4, 5 from Arm B. One more, g, is a skill defect
  whose repair is a row in `_knowledge/classes/PRIMITIVES.md`, so it stays open and flagged rather than patched here.
- **Six items are estate gaps and none of them was absorbed into a skill**: the transport property, the pacing interval,
  the inbox map, and the three fixtures and surfaces in Arm B's 6 to 9. Each is named in this record so it can land in the
  estate's own brief, which is the only place a fact about one company belongs.
- **Three items are corrections to the estate's record**: Arm B's 3, 4 and 5. The rule that would have prevented all three
  already existed in this library's FALSE POSITIVES sections, so these are not gaps in what the skills know. They are gaps
  in whether a record applies what the skills say.
- **The third bucket is empty.** Not one of the seventeen items was prevented by a skill: in every case the skilled lane
  either hit the same wall or never reached the arm. The skill's value on this run is width, and the width is real, but a
  library that claims prevention from this comparison would be claiming something neither arm measured.

## Where each line comes from

- Arm A's seven, quoted from the programme lead's relay of that lane's report, 2026-12-10 03:01 EET.
- Arm B's items, inferred from `2026-12-10-link-and-header-flows-dcbdf6de.md` at the sections named above, and items 1
  and 2 from the programme lead's relay, 2026-12-10 03:02 EET. The mapping is this lane's reading: the attempt file carries
  no numbered list.
- The counts and the two wall clocks, from the same relay; attempt 46's clock readings are its own, 00:53:52Z to
  01:00:24Z.
- What each patch changed, from the patch series r8 to r14 on this library.

**One patch in this series is the reason the rule about patches exists.** The recut of the file that carries these rules was
first cut from a lane's memory of `_shared/LANE-BRIEF.md`, and the tip had gained a paragraph in the hours since: a lane whose
scope forbids opening `playbooks/` records `skill: withheld` and the scope line it comes from, decided after Arm B withheld
rather than faked a receipt. Applied, the patch would have deleted the rule that Arm B's own behaviour created, and nothing in
a replay of earlier patches could have shown it. The diff against the tip showed it before it shipped. That is why the rule
says a patch is a diff against a named tip commit and that nothing else proves it applies.

**Counts here are computed, never maintained.** The library's numbers are derived by reading the ledger's Verified rows
against the index's numbered table, not by keeping a running total anywhere, because a hand-typed total and a hand-added
row disagree forever and nothing recomputes them. That is how two skills with two published cases each counted as having
none for a night: the ledger's Feeds column named `playbooks/bfla.md` and `playbooks/ssrf.md`, which are not files, and no
total was reading the rows to notice.
