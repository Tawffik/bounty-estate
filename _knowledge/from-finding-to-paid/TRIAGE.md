# Triage: what happens after you submit

The report is out. Now the programme owns the clock, and the only two things still in your hands are what you say next and whether you say anything at all. Our record has one appeal, one withdrawal at our own request, three duplicates and five rejections to learn from, and no case where a conversation with a triager changed a verdict.

## 1. The clock, as the programmes publish it

| Programme | What it publishes | What it means for you |
| --- | --- | --- |
| Bugcrowd Aiven | 75% accepted or rejected within **5 days** | a week of silence is a signal, not a norm |
| Bugcrowd Mattermost | 75% within **9 days** | same |
| Intigriti Superdrug | under 2 weeks to first response, **+3 weeks to decide**, 49 accepted of 714 (6.9%) | the decision is the slow part, and 14 of 15 submissions are rejected before anyone reads the write-up closely |
| GitLab | **1 hour** to first response, 2 months 1 week to bounty | the fast response is not the decision; do not read a fast reply as progress |
| Shopify | **11 months 3 weeks** to resolution | the money is a next-year event; plan the work accordingly |

Two consequences. First, a follow-up before the published triage window has passed is noise, and noise is what a triager remembers. Second, a programme that decides in five days and a programme that decides in eleven months are not the same investment even at the same price, which is a programme-choice question and lives in `CHOOSING-THE-PROGRAMME.md`.

## 2. Answering a triager's question without arguing

The one appeal in our record is S-020, NETOPIA 1.4.4, a merchant private key at a path built from two public facts. The reviewer's question was narrow and specific:

> "The attack only works if the merchant stored the key under a guessable filename in a guessable upload month, which the attacker cannot know in advance ... A predictable filename structure does not make the filename itself predictable. The filename contains a merchant-specific Seller Account ID, and unlimited retries do not make an unknown identifier realistically enumerable ... the AC:H assessment remains unchanged, report stays rejected as out of scope under rule 4.12."

The appeal answered with reasoning about repeatability. The verdict did not move. The autopsy's own line is the lesson: **"a fair reviewer with a narrow question deserves the specific answer, and here the specific answer did not exist."**

The rule that follows:

- **Answer the question that was asked, in the units it was asked in.** "Is the identifier derivable without merchant-private data" has two possible answers: here is the derivation, or I cannot show one. An answer about retries, effort or realism is a different question.
- **If the answer does not exist, say so and withdraw the claim.** Withdrawing a claim costs a report. Re-arguing a claim costs the reviewer's attention on the next one, which is the asset you actually need.
- **One reply per question.** A second reply to the same question is an argument. If the reviewer restates the clause, the conversation is over.

## 3. When to accept a severity downgrade, and when not to

Our record has no case of a severity negotiation that moved, in either direction. So this section is judgement (**J**) anchored on the one report where the severity was argued with a measurement rather than with language.

**Accept the downgrade when it follows from a fact you cannot change.** The Aiven report argues its own band down before anyone else does: "the migration client speaks RESP, and it surfaces only the target's first bytes ... There is no cross-tenant read and no data exfiltration here", and the vector it proposes is `C:L`, not `C:H`. That is a downgrade we made ourselves, from evidence. When a triager proposes the same move for the same reason, agreeing costs nothing and buys credibility for the next argument.

**Do not accept it when the reason is a fact you can test.** If the reviewer says the impact is not reachable and you have a run that reaches it, send the run, not a paragraph. If the reviewer says the class is out of scope and the programme's scope table says otherwise, quote the table with its date.

**Do not argue a severity you cannot measure.** S-020's appeal is the shape to avoid: it argued for a lower attack complexity without producing the derivation that would have justified it. A downgrade accepted on a measurement is worth more than a band defended on reasoning.

## 4. An informative close

An informative close is not a rejection of the technical work and should not be answered as one. What to do with it:

- **Record it with the reviewer's sentence**, not your summary of it. `_shared/REJECTION-AUTOPSY-2026-12-06.md` does this for eleven rows and quotes the mail id, which is why it can be read a month later.
- **Ask the scope question once, if the shape is in scope somewhere else.** The Superdrug row S-015 was withdrawn at his own request three weeks after submission, and the only platform line we hold is Intigriti support's "Please add a comment to the report stating it should be closed" (2026-03-30). That is a scope question answered too late, not a technical one.
- **Do not resubmit the same shape to the same programme.** S-023 and S-024 are the same defect as S-021 and S-022: a status changed and nothing else. Four reports under one clause is one lesson, learned four times.
- **Do not treat it as a hardening note unless the programme asks for one.** A vendor-facing note is a different deliverable with a different audience; the Mattermost `boards-addmember-guest-schemeadmin` finding is recorded as INFORMATIONAL and was never filed, which is a decision, not a default.

## 5. A duplicate that is not one

Three of our eleven were duplicates, all three genuine, all three preventable by reading the programme's disclosed reports for the function name. S-016 was closed as a duplicate of #3982920 **four minutes after filing**.

When you believe a duplicate is not one, the reply is one paragraph and three facts:

1. **The prior report's id**, and the sentence in it that covers what it covers.
2. **The one thing that differs**: a different function, a different parameter, a different caller, or a different consequence. "Same endpoint, different impact" is a real distinction; "same endpoint, more detail" is not.
3. **The test that shows the difference**, run, with its result. If the difference is only visible in the write-up, it is not a difference.

If those three cannot be produced, the close is correct and the honest move is to accept it and fix the gate that missed it.

## 6. When to stop replying

- **After the verdict repeats the clause.** S-020's second answer restated rule 4.12 and the AC:H assessment. Nothing after that changes the outcome.
- **After one reply to a question**, unless the reply asked a question of its own that was answered.
- **When the only remaining argument is about how hard the attack is.** Effort arguments do not move significance clauses; measurements do.
- **When the programme has already accepted a report from us on the same surface.** That is a relationship question, not an argument, and it belongs in the next filing rather than this thread.

## 7. The rule that prevents most of this: read the exclusion list first

Every triage failure in this file was cheaper to prevent than to argue.

| The clause | Where it is read | What it would have stopped |
| --- | --- | --- |
| Patchstack rule 3.9, a significance rule | the programme's published rules, before the write-up | four of our five rejections (S-021 to S-024) |
| Patchstack rule 4.12 and the AC:H question | same page | S-020, which needed one measurement before filing |
| Wordfence's by-name exclusion of missing authorization, IDOR, CSRF and business logic | the programme's scope page | our one ready finding, which is exactly that shape |
| Nextcloud pays no monetary bounties regardless of severity | the programme's policy page | any hour spent there |
| Bitwarden's in-scope assets all ineligible; Rocket.Chat swag only; mVDP and CVE-only routes $0 by design | the programme's page | filings that satisfy a metric and move revenue by zero |

**The rule: a programme's exclusion list is read before the report is written, not after it is rejected.** Reading it after is how a rejection becomes an argument, and an argument is the only thing in this file that ever cost more than it returned.

## 8. Recording the verdict

A verdict that lives only in a mailbox is not a record. Each row needs: the platform, the report id, the verdict in the programme's own words, the mail message id, the date, and the clause if one is named.

Three of our eleven rows fail that test today. The Intigriti verdicts for S-013, S-014 and S-015 were recorded from our own notes, not from the platform, because the verdict text sits behind a login. The autopsy labels them as the record's word rather than the platform's, which is the right handling and also the reason two of them cannot yet be used to argue anything: they are the Superdrug findings still being worked.

## 9. What this cannot tell you

- **We have never had a severity negotiation move**, so we cannot say what works. Section 3 is judgement, and it says so.
- **We have one appeal in the record.** One data point is not a policy.
- **We do not know how our triage behaviour reads to a programme.** No programme has told us, and the record carries no response-time or reply-quality signal.
- **Three verdicts are unverified** (S-013 to S-015), so any statement about how Superdrug triages rests on our notes rather than on the platform's words.
