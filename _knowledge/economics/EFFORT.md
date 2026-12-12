# Effort to payout, by class

How much hunting time one accepted report costs, where anything supports an estimate, and where nothing does.

**Read 2026-12-07.** This is the thinnest file in the directory and it says so in every row. No platform publishes
researcher hours. There is no public dataset of "hours per accepted report" on any bug bounty platform, and anyone who
quotes one is quoting an anecdote.

## 1. What public data can and cannot say

| What exists | What it measures | What it does not |
| --- | --- | --- |
| HackerOne's average time to first response, triage, bounty and resolution | the programme's own queue | the researcher's time. A 1-hour first response at GitLab says nothing about the 40 hours before the report existed |
| Bugcrowd's "75% accepted or rejected within N days" | the programme's decision speed | anything about effort |
| Patchstack's monthly leaderboard | validated reports per researcher | hours. It is the only public measure of *output rate*, and output rate is not effort |
| Programme payout tables | price per accepted report | how many attempts preceded each acceptance |

**The one usable public throughput figure.** On Patchstack in the first five days of December 2026, 55 ranked researchers
produced 189 validated reports: a median of **1 validated report per researcher in 5 days**, a mean of 3.44, with the top
two holding 105 of the 189 and 14 researchers holding none (E6). If a working month is 20 days, the median ranked
researcher on that programme validates about **4 reports a month**. That is the output of people who are already good at
it, on the surface with the least duplicate pressure in the industry. It is a ceiling on what a competent operator
produces, not an average across the population.

## 2. What our own record can say

| Fact | Value | Source |
| --- | --- | --- |
| First filing to last filing in the answered set | 2026-03-31 to 2026-12-03, **247 days** | FILING-RECORD |
| Filings with a verified answer | 11 | FILING-RECORD |
| Accepted | 1 | FILING-RECORD |
| Paid | 0 | FILING-RECORD |
| Fastest batch of filings | **5 reports filed in 8 minutes 45 seconds** (2026-12-02, 15:13:15Z to 15:22:00Z) | FILING-RECORD |
| Accepted per filing | **9.1%** | derived |
| Paid per filing | **0%** | derived |
| Time spent per candidate | **not recorded anywhere in the estate** | absence |

That last row is the problem. Not one row in the repository carries a start time, an end time or an estimate for the work
that produced a finding. The 8m45s batch measures filing, not hunting: the five reports were already written when the
clock started.

## 3. Effort per accepted report, by class

Every row names its basis. Where the basis is our own record, it is one or two data points and is marked as such.

| Class | What we have measured | What public data adds | Estimate of hours per **accepted** report | Confidence |
| --- | --- | --- | --- | --- |
| **WordPress plugin, authorization or logic** | 5 candidates produced and filed in one batch, 0 accepted at Patchstack; 1 accepted and fixed at Brainstorm Force, unpaid | Patchstack pays $125 to $250 for this class at 1K-5K installs and rejects status-change impacts by rule | **undefined: zero accepted in six attempts.** Finding effort is low, 1 to 3 hours a candidate, but the acceptance rate is the whole cost | measured, and the measurement is a zero |
| **WordPress plugin, High Threat (RCE, file upload, auth bypass, options update)** | nothing. Never hunted this class | Wordfence: in scope at 25 installs; real awards $4,290 to $15,600 for this family | **no basis.** The class has never been attempted here, and the finding rate on a 25-install plugin is unknown to us | none |
| **WordPress plugin, SQL injection or stored XSS** | nothing | Wordfence: in scope at 500 installs; real awards $4,224 and $5,500 to $5,761 | **no basis** | none |
| **IDOR / object read on a large SaaS** | one drafted candidate (GitLab Maven virtual registry) that has consumed several lanes over days and is still unfiled | GitLab and Shopify publish 1-hour and 3-day first responses; neither publishes how long the reporter took | **2 to 8 hours per candidate** if the object model is already understood, **1 to 3 days** if it is not. Both are judgement | low |
| **Chain to account takeover** | nothing filed | the chain pays a median 6.1x the read on the same programme | **no basis.** The multiplier on price is measured; the multiplier on effort is not | none |
| **SSRF** | one candidate (Aiven Valkey migration) written with video and screenshots, parked, never filed | Wordfence paid $3,971 once; Cloudinary excludes external SSRF | **at least 1 day per candidate** for a report with a working repro and a duplicate check. One data point | very low |
| **Information disclosure** | 2 filed at Intigriti, 0 paid | Superdrug pays $780 on average across all accepted classes | **1 to 2 hours a candidate.** Cheap to find, and priced near zero at the programmes we took it to | low |
| **Crypto / signature verification** | 3 filed at OKX, 3 duplicates, 0 paid | OKX pays $401 to $5,000 by severity | **no basis**, and the duplicate rate on a public SDK is the binding constraint, not the hours | none |

## 4. The model, with its inputs named

**The working assumption, and it is an estimate with no measurement behind it.** One accepted report costs us **6 hours**
from first look to filed. Nothing in the estate measures this: no finding row carries a start or stop time, and the only
timing evidence is the 8m45s filing batch, which measures filing and not hunting. The figure is judgement, it is labelled
as judgement, and it should be replaced by the time log in section 6 after ten candidates. It is load-bearing, so here is
its sensitivity: at 3 hours every dollars-per-hour figure below doubles, at 12 hours they halve, and at 6 hours they are
what the table says. If the real cost turns out to be 12 hours, the recommendation in section 5 does not change, because
the programme comparison moves every row by the same factor and the class comparison moves it by 6x.

Dollars per hour = (acceptance rate) x (price per accepted report) / (hours per candidate).

Every input is currently an estimate except the acceptance rate, which is measured and bad.

| Scenario | Acceptance | Price per accepted | Hours per candidate | **$ per hour** |
| --- | --- | --- | --- | --- |
| Our record, at Patchstack prices for our class | 9.1% | $200 | 3 | **$6.07** |
| Our record at the working assumption of 6 hours | 9.1% | $200 | 6 | **$3.03** |
| Our record, if the same reports had gone to Shopify's medium average | 9.1% | $3,956 | 6 | **$60.00** |
| A Wordfence High Threat report, at our measured acceptance rate | 9.1% | $4,290 | 8 | **$48.80** |
| A realistic target after the filing rules in [OUR-RECORD.md](OUR-RECORD.md) | 25% | $1,385 | 6 | **$57.71** |

The second row is the argument of this whole directory in one line: **the same work, the same acceptance rate, and a
20x difference in dollars per hour, decided by which programme the report went to.**

The fourth row is the only one that requires something to change rather than something to be re-labelled, and its 25%
acceptance rate is an assumption, not a measurement. It is the number that should be tested over the next ten candidates.

## 5. The number that can fail

Pick one: **accepted reports per ten candidates filed.** It is the only quantity here that (a) we control, (b) can be
counted without anyone's cooperation, and (c) fails visibly.

- Today it is **1 in 11**, and the one was unpaid.
- A programme choice that works would move it to 2 or 3 in 10 within a month, because the programmes with published
  averages of $1,385 to $3,956 reject on significance rather than on class.
- If it is still 1 in 10 after ten more filings under the new rules, the class mix is wrong and the hours should move to
  the High Threat WordPress classes, where the price is $4,290 to $15,600 and our finding rate is unknown but the
  duplicate pressure is lowest.

## 6. What would turn every row above from an estimate into a measurement

A time log. Two timestamps per candidate, start and stop, in the finding's own row, recorded by the lane that does the
work. Ten candidates gives the first real hours-per-accepted-report figure this estate has ever had, and it costs nothing
but discipline. Until then, treat every hour figure in this file as judgement wearing a number's clothes.
