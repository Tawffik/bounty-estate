---
name: chain-proof
description: Use when a chain has been assembled and the question is how to prove it end to end without touching anyone else's data - a deployment you own, two accounts you own, a seeded victim, and a replay script that shows every hop.
triggers: [chain proof, end to end, account takeover proof, seeded accounts, replay script, local deployment, poc, evidence, two accounts]
class: [axis gap: bypass and chains; composition, no single CWE]
owner: AT-06 class knowledge
used-by: web-front, api
feeds: [playbooks/chain-building.md, playbooks/idor-object-level.md, _shared/EVIDENCE-STANDARD.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/api-contract-first.md]
---

# chain-proof

## WHEN TO USE

- A chain is assembled and the end state needs a victim: a session, a mailbox, a token, an account.
- The target is live and the last hop would touch another person's data.
- A report is about to claim account takeover and the evidence is a screenshot of a page that could be your own.

## THE PRIMITIVE

A chain is proven when the end state is reached **with accounts you control and data you created**. There are two ways to get there, and the stronger one does not touch the target at all: run the product's own code at the affected commit in a container, seed an attacker identity and a victim identity yourself, and replay every hop against your own deployment. The live target then only ever sees the hops that are harmless alone.

The artifact is the hop list, the seed, the replay, and the end state - a session or a token you can show - with the statement of which hops ran against the live target and which ran against your deployment.

## THE REAL CASE

**HackerOne #3608199, Basecamp, reported by xavlimsg, 2026-03-16.** The sink was small: the account import page rendered the selected local filename with `innerHTML` instead of `textContent`, on `/account/imports/new`. The reporter's own account of why that mattered is the class: the form "already contains the victim's session and a valid CSRF token", so a crafted `.zip` filename could inject a second submit control with an attacker-chosen `formaction` and turn the filename preview into an authenticated request gadget. The demonstrated chain: make the victim's browser submit an email-change request to an attacker-controlled address, the application mails the confirmation link to that mailbox, the reporter redeems it, the application issues a fresh authenticated session, and the victim's account and profile edit page return 200. He validated it on a local Docker deployment of commit `4211e20a663eb5ad8d4ca3340a1f8d247472c4dc`, with a seed script for the attacker mailbox and the victim owner account, a replay script for the full chain, and a Playwright PoC for a second impact, account deletion. Read at
https://hackerone.com/reports/3608199

That is the file's standard, in one report: a live-code deployment, identities the reporter created, a seed, a replay, and an end state that is a session rather than a claim.

## THE TEST

1. Write the hop list and the end state before touching anything, and mark each hop as safe-alone or needs-a-victim.
2. Build the environment: the project's own code at the affected commit in a container, or the target's own sandbox or test tenant where the programme provides one.
3. Seed both identities yourself: the attacker account and the victim account, with a mailbox you can read (a local capture service) and any object the chain needs.
4. Replay the hops in order, recording the value carried at each one, and confirm the end state: a session cookie you can use, a token, a record you can read.
5. Re-run from a clean seed to prove reproducibility, because a chain that works once may be state-dependent.
6. Against the live target, execute only the hops marked safe-alone, and record them with the same requests. Stop before the hop that would need another user's session or data.
7. Stop: the report carries the hop list, the seed, the replay output, and the end state, with the live-versus-local boundary stated for each hop.

**Artifact the attempt carries.** The hop list with the live-or-local boundary per hop, the seed that creates both identities, the replay output, and the end state - a session or a token you can show.

**Stop condition.** No hop that touches another person's account, session, mailbox or data is run against the live target. The victim is always an identity you created, and the end state is proved against your own deployment or your own accounts.

## THE CONTROL

- **The clean-seed replay.** Same result from a fresh environment is the control for state dependence.
- **The chain with the fix applied** fails at the named hop, which shows the hop is the defect rather than a coincidence.
- **The victim account you created** is the control for every "victim" claim: it has an id you can point at, and it is yours.
- **The live target's harmless hops** produce the same responses as in your deployment, which is what licenses the local result to describe the live one.

## FALSE POSITIVES

- **A chain proven only against a real user's account.** That is not a proof, it is an incident.
- **A screenshot of a page that could be your own session**, presented as the victim's.
- **A PoC with manual steps that are not in the script**, which no reviewer can reproduce.
- **A local deployment at a different commit** from the affected version, where the hop behaves differently.
- **An end state that is a redirect or a 200**, rather than a session, a token or a record.

## WHAT IT PAYS

It pays by making an account-takeover claim reproducible and safe: Basecamp's report could be filed because the strongest demonstrated path ran against a deployment the reporter built, with a seed and a replay. The same discipline is what lets a lane file a chain on a programme whose scope forbids touching other users at all.

On this estate the pairing is `playbooks/chain-building.md` for assembling the hops and this file for proving them, and `_shared/EVIDENCE-STANDARD.md` for what an attempt header must carry.

## BENCHMARK

Accepted:

- The hop list with the live-or-local boundary marked per hop.
- The seed and the replay, runnable by someone else.
- The end state, shown as a session or a token.
- The clean-seed re-run.

Rejected:

- A chain proven on a real user's account.
- A manual PoC with steps missing from the script.
- A 200 presented as account takeover.
- A local deployment at the wrong commit.
- A claim that a hop "would work" on the live target, unexecuted.

## SOURCES

- [S1] https://hackerone.com/reports/3608199 - Basecamp, reported by xavlimsg, 2026-03-16: `innerHTML` on the import filename preview turning a crafted `.zip` name into an authenticated request gadget, the email-change to a controlled mailbox and the fresh session that followed, validated on a local Docker deployment of commit `4211e20a663eb5ad8d4ca3340a1f8d247472c4dc` with a seed script, a replay script and a Playwright PoC.
