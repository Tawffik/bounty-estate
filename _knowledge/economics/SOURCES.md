# The E register - economics sources

One key per page, with the URL, the date read, the grade and what it supports. A key is not a citation by itself; this
file is.

**Why the keys are `E` and not `S`.** The `S` register in `_knowledge/sources/SOURCES.md` is the stack library's, and
every `S` key is backed by a stored capture under `sources/captures/`. These rows are prices, and a price is only worth
what its date says: a stored copy of a payout table is less useful than the date it was read, and it would go stale in a
way a captured PDF does not. The two registers stay separate so neither one's rule is broken.

**Grades.** `V` read from the source that owns the fact. `O` one organisation's published claim that nobody independent
checked. `J` judgement, or arithmetic on top of published figures.

| Key | Source | Read | Grade | What it supports |
| --- | --- | --- | --- | --- |
| E1 | https://bughunters.google.com/about/rules/google-friends/6625378258649088/google-and-alphabet-vulnerability-reward-program-vrp-rules | 2026-12-07 | V | Google VRP class x asset-tier reward table, information tiers, action criticality, the 0.8x/1x/1.2x quality multiplier, and the worked IDOR and XSS examples |
| E2 | https://security.apple.com/bounty/categories/ | 2026-12-07 | V | Apple Security Bounty maximum reward by entry point, end point and class, including the $50,000 logic-flaw bucket and the $1,000,000 iCloud account-data line |
| E3 | https://www.wordfence.com/threat-intel/bug-bounty-program/ | 2026-12-07 | V | Wordfence High Threat and Common-and-Dangerous class lists with their install thresholds, the out-of-scope list, the $5 floor, the $31,200 / $32,760 ceilings, the twenty Hall of Fame awards with class, amount, CVE and date, and the all-time $1,114,443 across 10,933 published submissions |
| E4 | https://patchstack.com/bug-bounty/ | 2026-12-07 | V | Patchstack payout table by active installs and authentication prerequisite, the $10,000 monthly pool, the 500-install and no-admin floor, and the npm eligibility floor of 100,000 weekly downloads |
| E5 | https://patchstack.com/database/leaderboard/all | 2026-12-07 | V | 16,158 total reports and $457,285 all-time payouts |
| E6 | https://patchstack.com/database/leaderboard/december-2026 | 2026-12-07 | V | 189 validated reports by 55 researchers in the first five days of December 2026, per-researcher report counts and rejection rates, the $10,000 pool, and the $559,435 all-time figure that contradicts E5 |
| E7 | https://hackerone.com/gitlab | 2026-12-07 | V | GitLab's 1-hour average first response, 2 months 1 week to bounty and to resolution, the severity averages and bands, the rewards summary date of 22 Nov 2021, and the Signal requirement |
| E8 | https://hackerone.com/gitlab/policy_scopes | 2026-12-07 | V | GitLab's 5,137 reports received in 90 days, $680,582 paid in 90 days, 2,315 reports resolved, 1,379 hackers thanked, 19 assets and 87% response efficiency |
| E9 | https://hackerone.com/shopify/policy_scopes | 2026-12-07 | V | Shopify's 2,034 reports received in 90 days, $1,321,237 paid, 2,585 resolved, 1,233 hackers, 24 assets, 44% response efficiency, the severity averages and bands, and the per-asset resolved counts with the five assets added 10 Nov 2026 |
| E10 | https://hackerone.com/okg/policy_scopes | 2026-12-07 | V | OKX's severity bands and averages ($401 / $644 / $2,407 / $5,000), the $30,000 to $1,000,000 discretionary tier, 99% response efficiency, and the go-wallet-sdk asset |
| E11 | https://hackerone.com/automattic/policy_scopes | 2026-12-07 | V | Automattic's 1,437 reports in 90 days, $20,000 to $25,000 paid, $100 to $150 average bounty and 30 assets |
| E12 | https://hackerone.com/wordpress/policy_scopes | 2026-12-07 | V | WordPress core's 2,289 reports in 90 days, $25,000 to $30,000 paid, $150 average bounty and 23 assets |
| E13 | https://hackerone.com/nextcloud/policy_scopes | 2026-12-07 | V | Nextcloud's 355 reports in 90 days, $16,820 paid, $150 average bounty, 1,191 resolved and 94 assets, which is what the page still shows |
| E14 | https://app.intigriti.com/programs/aswatson/superdrug/detail | 2026-12-07 | V | Superdrug's 714 submissions, 49 accepted, $780 average payout, $38,195 total payouts, and the last-90-day response times (under 2 weeks to first response and triage, +3 weeks to decide), plus the Tier 1 to Tier 5 asset structure |
| E15 | https://bugcrowd.com/engagements/mattermost-mbb-public | 2026-12-07 | V | Mattermost's 261 rewarded vulnerabilities, 75% validated within 9 days, $329.41 average payout, and the P1 to P4 bands |
| E16 | https://bugcrowd.com/cloudinary | 2026-12-07 | V | Cloudinary's 217 rewarded vulnerabilities, $3,750 average payout, the two asset groups with different P1 and P2 bands, and the last-updated date of 27 Jan 2025 |
| E17 | https://bugcrowd.com/engagements/aiven-mbb-og | 2026-12-07 | V | Aiven's 173 rewarded vulnerabilities, 75% validated within 5 days, $4,469.20 average payout, and the Database Services Tier 1 bands (P1 $16,500 to $23,100 down to P4 $660 to $990) and Tier 2 bands |
| E18 | `_shared/FILING-RECORD-2026-12-06.md` (this repository) | 2026-12-06 | V | The eleven verified verdicts with their ids and mail message ids, the eight without a verified verdict, the bounced Vercel send, the thirteen unsent rows, and the filing timestamps including the five-in-nine-minutes Patchstack batch |
| E19 | `_shared/REJECTION-AUTOPSY-2026-12-06.md` (this repository) | 2026-12-06 | V | The reviewer's own sentence for each of the eleven adverse outcomes, the single change that would have avoided each, and the finding that four of the five Patchstack rejections are one write-up defect |
| E20 | `_shared/MONEY-MAP.md` (this repository), built from live reads on 2026-12-06 | 2026-12-06 | O | Shopify's time to triage (3 weeks 8 hours) and time to resolution (11 months 3 weeks), the Nextcloud suspension notice, the WordPress core and Automattic exclusions, and the Patchstack npm scope change of 2026-12-01. Grade O because it is a prior lane's read of the pages, not this file's |
| E21 | `programmes/_INDEX.md` and `submissions/_SUBMITTED.md` (this repository) | 2026-12-06 | V | The per-programme money bands as the estate records them, the money queue order, and the filing status of every row |
| E22 | https://hackerone.com/gitlab/hacktivity | 2026-12-07 | V | Individual disclosed GitLab awards with reporter handles and amounts, which is what made the per-asset report pressure readable. The page renders client-side and only the first cards were returned |
