# Programme quality, not programme size

Which programmes pay per submission, triage in days rather than months, and are worth an hour. Ranked for a researcher
who can enter them today, with the ones to stop reading and the reason.

**Read 2026-12-07.** Every figure below comes from the programme's own page on that date unless the row says otherwise.

## 1. The one metric that compares them

Total paid in a period divided by reports received in the same period. It is the closest thing public data offers to
expected value per submission, and it is the only figure that punishes a programme for volume it does not pay for.

It is an estimate and it has four known errors: payment lags receipt (Shopify resolves in 11 months, so its 90-day
payment is not its 90-day intake), the mix of classes inside each figure is unknown, a programme can pay a lot to a
few people, and - the one that matters most - **the two columns below use different denominators.** The `$ per
submission` figure divides by every report the programme received. Every `average bounty` figure is computed over
**rewarded reports only**, because that is the only number platforms publish. So an average bounty is an **upper bound
on what a rewarded report pays, not an expected value per submission**: every duplicate, informative, out-of-scope and
spam report is missing from its denominator. Where a row shows both, the per-submission figure is the honest one; the
average tells you the size of a win, not the odds of one. It is still the best comparator available, because the
alternative is comparing a maximum to an average.

| Programme | Reports received, 90 days | Paid, 90 days | **$ per submission** (all submissions) | Average bounty (**rewarded reports only**) | Source |
| --- | --- | --- | --- | --- | --- |
| Shopify | 2,034 | $1,321,237 | **$649.58** | $500 to $900 | E9 |
| GitLab | 5,137 | $680,582 | **$132.49** | $1,000 to $1,370 | E7, E8 |
| Wordfence | 582 in the last 30 days, 10,933 all-time | $1,114,443 all-time | **$101.93** | up to $31,200 - **a maximum, not an average** | E3 |
| Superdrug (Intigriti) | 714 all-time | $38,195 all-time | **$53.49** | $780 | E14 |
| Nextcloud | 355 | $16,820 | **$47.38** | $150 | E13 |
| Patchstack | 16,158 all-time | $457,285 all-time | **$28.30** | by install band | E5 |
| Automattic | 1,437 | $20,000 to $25,000 | **$15.66** | $100 to $150 | E11 |
| WordPress core | 2,289 | $25,000 to $30,000 | **$12.01** | $150 | E12 |
| **Median across the eight** | | | **$50.44** | | |

OKX, Mattermost, Cloudinary and Aiven publish an average payout but not a submission count, so they cannot sit in this
table. They sit in section 2 with what they do publish.

## 2. The rest of the quality signals

| Programme | Time to first response | Time to triage | Time to bounty or decision | Floor | Acceptance signal | Page freshness |
| --- | --- | --- | --- | --- | --- | --- |
| GitLab | 1 hour | 5 business days (SLA) | 2 months 1 week | $100 band floor | 5,137 reports against 19 assets: **270 per asset per quarter** | live |
| Shopify | not on the scopes page | 3 weeks 8 hours (E20, read 2026-12-06) | 11 months 3 weeks to resolution (E20) | $500 band floor | 2,034 reports against 24 assets: **85 per asset per quarter** | live, 5 assets added 10 Nov 2026 |
| OKX | response efficiency 99% | not published | not published | $50 | not published | bounty updated 7 Oct 2026 |
| Superdrug (Intigriti) | under 2 weeks | under 2 weeks | **+3 weeks to decide** | none stated | **49 accepted of 714 submissions: 6.9%** | live |
| Mattermost (Bugcrowd) | 75% accepted or rejected within 9 days | same | same | P4 $150 | 261 rewarded, volume not published | updated 26 Nov 2026 |
| Aiven (Bugcrowd) | 75% accepted or rejected within 5 days | same | same | P4 $660 (Tier 1) | 173 rewarded, volume not published | updated 28 Sep 2026 |
| Cloudinary (Bugcrowd) | not published | not published | not published | P4 $0 | 217 rewarded, volume not published | **stale since 27 Jan 2025** |
| Patchstack | not published | not published | not published | $50 payout minimum, 500-install eligibility floor | **median ranked researcher rejects 33.33% of reports**; the top two reject 25.3% and 10.42% | live |
| Wordfence | not published | not published | not published | $5 | 582 submissions in the last 30 days | live |
| Automattic | not published | not published | not published | $100 | 1,437 reports, $20-25k paid | live |
| WordPress core | not published | not published | not published | none stated | 2,289 reports, $25-30k paid | live |

Three things worth pulling out of that table:

- **GitLab's one-hour first response is real and it is not the bottleneck.** It resolves in 2 months 2 weeks, which is
  fast for a platform, and it receives 270 reports per asset per quarter, which is not.
- **Bugcrowd's "75% within N days" is the best triage signal published anywhere here.** Aiven at 5 days and Mattermost
  at 9 days both beat GitLab's 2 months to bounty and Superdrug's 3 weeks to decide.
- **The informative rate is not published by anyone.** The closest public numbers are Intigriti's accepted share (6.9%)
  and Patchstack's per-researcher rejection rates (median 33.33% across 55 ranked researchers in December 2026). Neither
  is the same thing, and no programme here publishes how many reports it closes as informational.

## 3. Ranked, for us, as of 2026-12-07

Ordered by what we can actually reach this month, not by what pays most per report.

| Rank | Programme | Why here | What blocks it |
| --- | --- | --- | --- |
| 1 | **Wordfence** | $101.93 per submission (all submissions), a $5 floor, the cheapest paying surface in the industry (High Threat classes in scope at 25 installs), and our account already exists with no restriction | The class gate. Missing authorization, IDOR, CSRF and business logic are out of scope by name, which is exactly what our ready finding is. The reachable classes are the six High Threat ones |
| 2 | **Patchstack** | $28.30 per submission is low, but duplicate pressure on a zero-CVE plugin is close to nil and the surface is free to reach. The npm side is five days old | The account is restricted until 2026-12-09 17:22:47 EET and joining needs one accepted report. Also: rule 3.9, which rejected four of our five |
| 3 | **Bugcrowd Aiven** | **$4,469.20 average payout - the average across 173 rewarded reports, not across submissions.** Bugcrowd publishes the average and the rewarded count, not the submission volume, so every unpaid report - duplicate, informative, out of scope, spam - is missing from the denominator: the figure is an **upper bound on what a rewarded report pays, not an expected value per submission.** The 75%-within-5-days signal is unaffected, because a duplicate is a rejection and so already sits inside the triage number. The band pays P3 $1,650 to $4,620 | **One candidate, and it is closed by his decision rather than by a measurement.** `_QUEUE.md` **AV-1** - the Valkey migration host filter accepts link-local, RFC1918 and metadata hosts and the service dials them - is written, with a video, and he refused it on 2026-12-07 (`programmes/aiven/STATE.md`, decision row): not proven enough to file, and he files, we never file. The row is `dropped`, so this programme's next row is a fresh one and not a re-open of this. The duplicate check stands at UNKNOWN-CLOSED as history |
| 4 | **Bugcrowd Mattermost** | $329.41 average (**over rewarded reports only** - 261 rewarded, submission volume not published), 9-day validation, four packages already written | Enterprise licence for the best surface. The four packages are worth about $900 together and wait on his decision, not on work |
| 5 | **GitLab** | The largest verified money per report we can name ($1,000 to $1,370 average **over rewarded reports only**, $680,582 in 90 days) and a 1-hour first response | 270 reports per asset per quarter and a Signal gate. One drafted candidate, held on a design question. This is a filing, not a hunt |
| 6 | **Shopify** | Highest ceiling anywhere on this list ($134,797 average critical, **rewarded only**) and five assets with zero resolved reports added 10 Nov 2026 | 11 months 3 weeks to resolution, no candidate, no duplicate check |
| 7 | **Intigriti Superdrug** | $780 average payout (**rewarded only**; the 6.9% acceptance below is the per-submission figure) and a surface we know better than anyone | 6.9% acceptance, 3+ weeks to decide, and four filings that returned $0. It is the lane with the most hours in and the least out |
| 8 | **OKX** | $401 to $5,000 by severity (bands, **not an average**), 99% response efficiency | Crypto SDK surface, and the three reports we filed there were one function three times |

## 4. Do not bother, and why

| Programme | Reason |
| --- | --- |
| **Nextcloud** | Payment suspended: the programme's own policy says no monetary bounties are paid regardless of severity, citing AI-generated reports (E20, read 2026-12-06; the policy text did not render on 2026-12-07). The statistics table still shows $153,513 paid to date and $16,820 in the last 90 days (E13, read 2026-12-07), which is exactly the trap: a programme that reads as a payer and is not |
| **WordPress core** | $12.01 per submission. 2,289 reports in 90 days against $25,000 to $30,000 paid. Too many people for too little, whatever the class |
| **Automattic** | $15.66 per submission, $100 to $150 average bounty, 1,437 reports in 90 days. The same code pays 6x more at Wordfence or Patchstack |
| **Cloudinary** | $3,750 average payout on a page last updated 27 Jan 2025, with 85 recon sheets of ours and no candidate. A stale page is not proof of death, but it is not a reason to spend hours either |
| **Bitwarden** | All in-scope assets are marked ineligible for bounty: a VDP with reputation only. 122 reports arrived in 90 days anyway |
| **Rocket.Chat** | Swag only. The policy talks about "eligibility under our swags" and the statistics carry no bounty figures |
| **mVDP and CVE-only routes** (mcp-use, apify-mcp-server) | $0 by design. A filing here satisfies a "filed this week" metric and moves revenue by zero |

## 5. How to read an unfamiliar programme page in two minutes

The checklist that produced the table above, in the order that rejects the most programmes fastest:

1. **Is there a date on the page?** If the last update is more than a year old, the payout may be historical. Cloudinary
   reads as a $3,750 payer and has not been touched since January 2025.
2. **Is there a floor?** A published minimum ($5 at Wordfence, $50 at Patchstack, $100 at GitLab) means small findings
   are priced rather than closed. No floor and no minimum band usually means the programme decides case by case.
3. **Is the average payout published with a submission count?** Bugcrowd publishes the average and not the count, so
   $4,469.20 at Aiven cannot be turned into an expected value. HackerOne publishes both, which is why section 1 exists.
4. **How many reports per asset per quarter?** GitLab 270, Shopify 85. Above about 100, the programme is picked over and
   a duplicate is the base rate rather than the exception.
5. **Does the programme price the class I am bringing, or does it exclude it by name?** Wordfence excludes four of the
   classes we file most; Superdrug excludes session-not-invalidated. Reading the exclusion list before the payout table
   is the single highest-value two minutes on any programme page.
6. **Does the payment exist at all?** Check for a suspension notice, an all-ineligible asset table, or a swag-only
   policy. Three of the seven programmes in section 4 fail on this alone.

## 6. What this file cannot tell you

- **Whether a programme will accept *your* report.** Nothing here is a prediction about a specific finding. The
  acceptance numbers are programme-wide and mix every class and every quality of write-up.
- **What a rejection costs.** Reputation, Signal and pending caps are real costs and none of them are priced here.
  Wordfence caps open reports at 10 for a Standard researcher and throttles a new researcher who files 10 out of scope
  reports in 7 days. GitLab and Shopify both gate on a past-year Signal of 1.0.
- **Anything about a programme's internal queue.** "Time to first response" is measured by the platform and can be met
  by an acknowledgement, not a triage decision.
