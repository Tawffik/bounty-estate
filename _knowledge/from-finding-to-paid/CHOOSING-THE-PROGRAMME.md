# Choosing the programme, from numbers

**Read 2026-12-07.** Every figure comes from the programme's own page on that date, or from `_knowledge/economics/PROGRAMMES.md` where that file records the read. The class of a finding sets its price; the programme sets whether that price is ever paid. We have spent three months choosing classes and have never written down which programme we were choosing them on.

## 1. What a programme publishes that lets you compute an expected value

Six things decide whether a number can be computed at all. Five of them are published by most programmes and the sixth, the one that matters, is published by almost none.

| What | Why it changes the decision | Who publishes it |
| --- | --- | --- |
| **Reports received** (the denominator) | The only figure that punishes a programme for volume it does not pay for | Eight of the twelve in our table. Not OKX, Mattermost, Cloudinary or Aiven |
| **Amount paid**, same period | The numerator. Payment lags receipt, so the two periods must be named | Eight |
| **Average bounty or average payout** | The size of a win, never the odds of one. Always over rewarded reports only | Most. See section 2 |
| **Floor** | What the smallest accepted report is worth, which is what a first filing actually earns | Aiven P4 $660 (Tier 1), Mattermost P4 $150, Patchstack $50 payout minimum, Wordfence $5, OKX $50, Automattic $100, GitLab $100 band floor, Shopify $500 band floor, Superdrug none stated, Cloudinary P4 $0 |
| **Triage time** | Hours are the cost of a filing; a programme that decides in five days is worth a class a programme that decides in eleven months is not | Bugcrowd publishes "75% accepted or rejected within N days": Aiven 5, Mattermost 9. Superdrug +3 weeks to decide. GitLab 1 hour to first response, 2 months 1 week to bounty. Shopify 11 months 3 weeks to resolution |
| **Reports per asset per quarter** | The best public proxy for duplicate pressure: how many other people are on the same surface | GitLab 270 (5,137 reports, 19 assets), Shopify 85 (2,034 reports, 24 assets). Nobody else publishes both sides |

The one number almost nobody publishes is **how many submissions never become a paid report**. No programme in our table publishes an informative rate. The closest public substitutes are Intigriti Superdrug's accepted share (49 of 714 = 6.9%) and Patchstack's per-researcher rejection rate (median 33.33% across 55 ranked researchers, December 2026). Neither is the same thing, and neither is the denominator of an average bounty.

## 2. The denominators rule

Four different numbers get called "the bounty" and on the same programme they differ by an order of magnitude. Every number in this directory names which one it is.

| Kind | Computed over | What it is | What it misleads you into |
| --- | --- | --- | --- |
| **Band** | nothing, it is a published range | min and max for a severity or class | reading the max as reachable. GitLab's top band is $20,000 to $35,000; its average across all paid reports is $1,000 to $1,370 |
| **Average bounty** | rewarded reports only | mean paid amount per paid report, by severity | Shopify's average medium bounty is $3,956; the same page's dollars per submission is $650 |
| **Average payout** | rewarded reports only, last 3 months | Bugcrowd's own form | Aiven's $4,469.20 is real and is per rewarded report. It is not what a submission is worth |
| **Dollars per submission** | every report received | total paid in a period divided by reports received in the same period | nothing, if the period and the class mix are named. This is the honest comparator |

**An average payout is an upper bound on a rewarded report, not an expected value per submission.** Every duplicate, informative, out-of-scope and spam report is missing from its denominator. That is not a technicality: 3 of our 11 answered filings were duplicates and 5 were rejected, so our own record sits at 1 accepted in 11 while the average payout of the programmes we filed to would have described a very different year.

**The absence of a number means you cannot compute the value, not that the value is high.** When a programme publishes an average payout and no submission count, the arithmetic that follows is an assumption wearing a number's clothes. Work it honestly:

- Aiven: $4,469.20 average payout over 173 rewarded reports, submission volume not published. At Superdrug's published acceptance rate of 6.9%, that is about **$308 per submission** (J: $4,469.20 × 0.069 = $308.4). At a 2% acceptance rate it is $89. Nobody knows which.
- For Aiven to beat Shopify's published $649.58 per submission, its acceptance rate would have to exceed **14.5%** ($649.58 ÷ $4,469.20). Nobody publishes an acceptance rate that high: the highest published figure in our table is Superdrug's 6.9%, and Aiven publishes no rate at all.
- Patchstack: $28.30 per submission over 16,158 all-time reports. That number is computable and it is low, and no average payout rescues it.

## 3. Worked comparison: one finding, three programmes

The finding: a broken access control read on a component, accepted, at the average for its class. Same work, same write-up, three payers. Figures from `PROGRAMMES.md` section 1 and section 2, read 2026-12-07.

| | Patchstack | GitLab | Shopify |
| --- | --- | --- | --- |
| Dollars per submission (all submissions) | **$28.30** | **$132.49** | **$649.58** |
| Price of this class | $125 to $250 at 1K-5K installs | average medium bounty $1,385 (rewarded only) | average medium bounty $3,956 (rewarded only) |
| Floor | $50 payout minimum, 500-install eligibility | $100 band floor | $500 band floor |
| Triage | not published | 1 hour to first response, 2 months 1 week to bounty | 11 months 3 weeks to resolution |
| Duplicate pressure | low on a zero-CVE plugin | **270 reports per asset per quarter** | 85 reports per asset per quarter |
| Class gate | rule 3.9: a status change is not a loss. Four of our five rejections | none by class, a Signal gate on the asset | none by class |
| What 11 submissions are worth here | **$311** | **$1,457** | **$7,145** |

Read the last row as a comparison of rates, not a promise: eleven submissions is not a strategy and Shopify's money arrives in 2027. What the row does say is that the same eleven filings were worth 23 times more at one payer than another, and our eleven earned zero at the payer that pays $125 to $250 for the class and nothing at all for two of the classes we brought.

Two things follow, and both are in `OUR-RECORD.md`:

1. **The class was not wrong. The programme was.** A broken access control finding on a 3,000-install WordPress plugin pays $125 to $250 at Patchstack. The same class on a large SaaS pays a medium average of $1,385 at GitLab and $3,956 at Shopify. We filed five at Patchstack and none at the others.
2. **The programme whose page reads best may pay nothing.** Nextcloud's statistics table still shows $153,513 paid to date and $16,820 in the last 90 days, and its own policy says no monetary bounties are paid regardless of severity (E20 read 2026-12-06; the policy text did not render on 2026-12-07). Bitwarden's in-scope assets are all marked ineligible for bounty. Rocket.Chat is swag only. A programme that reads as a payer and is not is the most expensive kind of mistake, because it costs the hours and returns the reputation.

## 4. Does the programme price the class you are bringing, or exclude it by name?

This is a scope question, and it is answered before the finding is written up, not after it is rejected.

| Programme | The class gate, in the programme's own words |
| --- | --- |
| **Wordfence** | Missing authorization, IDOR, CSRF and business logic are **out of scope by name**. The reachable classes are the six High Threat ones. Our one ready finding is exactly the excluded shape, and the $101.93 per submission does not change that |
| **Patchstack** | Rule 3.9, a significance rule: a report has to name a loss. Four of our five rejections were "a status changed" |
| **Superdrug (Intigriti)** | 6.9% acceptance (49 of 714) and +3 weeks to decide. Four filings, $0 |
| **Nextcloud** | No monetary bounties regardless of severity |
| **Bitwarden** | All in-scope assets ineligible for bounty |
| **Rocket.Chat** | Swag only |
| **mVDP and CVE-only routes** (mcp-use, apify-mcp-server) | $0 by design. A filing satisfies a "filed this week" metric and moves revenue by zero |

Where the class is priced, price it by the payer's table. Three of the ten programmes in `PROGRAMMES.md` price by class at all; the rest price by CVSS severity, install count or asset tier, and the class only matters through the severity a reviewer gives it. Where a row in that file needs that mapping it is marked `J` and says what it assumed.

## 5. The decision rule, with the numbers behind it

| Rule | The number |
| --- | --- |
| Rank programmes by dollars per submission, then by whether you can reach the surface this month. Not by the size of the band | $12.01 (WordPress core) to $649.58 (Shopify) per submission across eight programmes, median $50.44 |
| Do not file a class the programme excludes by name, however good the finding | Wordfence's excluded list covers the class of our one ready finding; $101.93 per submission does not buy past a scope clause |
| Treat an average payout with no submission count as a ceiling, and write the assumption next to it | Aiven $4,469.20, 173 rewarded, denominator unknown: $308/submission at 6.9% acceptance, $89 at 2% |
| Weight duplicate pressure by reports per asset per quarter, not by total reports | GitLab 270, Shopify 85; the rest publish nothing |
| No more than two filings per programme per week until one is accepted | 5 Patchstack filings in 9 minutes produced 5 rejections, and the later ones reused an argument the first had already lost |

## 6. What this cannot tell you

- **No programme publishes an informative rate**, so no expected value computed here is complete. Every dollars-per-submission figure is an estimate with payment lag and an unknown class mix inside it.
- **Four of the twelve programmes in our table cannot be ranked at all** on expected value, because they publish a payout and not a denominator.
- **We do not know our own hours.** No row in the estate carries time spent, so nothing here converts a rate into an hourly return. `EFFORT.md` is built from filing timestamps and one measured batch.
- **A price read on 2026-12-07 is a price for that day.** Cloudinary's page has not been updated since 27 January 2025 and its $3,750 average payout is not evidence that anyone is being paid today. Re-read before relying.
