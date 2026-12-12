fetched 2026-12-09 04:00  by the knowledge lane from https://securesiteready.com/en/research/wordpress-plugins-2026-11  (the capture was committed 2026-12-07 with no fetch time recorded; the page text is unchanged; no class row anchors this capture)

[1] WordPress Plugin Vulnerability Report: Top 3,000 (Nov 2026) | Security Ready — securesiteready.com (2026-11-24)
https://securesiteready.com/en/research/wordpress-plugins-2026-11

WordPress Plugin Vulnerability Report: Top 3,000 (Nov 2026) | Security Ready

# We counted the vulnerabilities in 3,000 popular WordPress plugins

We took the 3,000 most-installed WordPress plugins and counted every publicly disclosed vulnerability on record. About 70% have at least one, and the number disclosed each month has climbed sharply since the summer. The good news: only about 4% have a vulnerability with no fix yet. Most of the risk goes away when you update.

## The short version

- ✓ Of the top 3,000 plugins by active installs (2,998 after removing duplicates), 2,088 (about 70%) have at least one disclosed vulnerability.
- ✓ Only 124 plugins (4.1%) have a vulnerability with no fixed version yet. For almost everything else, updating to the latest version is the fix.
- ✓ 5,708 vulnerabilities were disclosed in the last 12 months. From January to May 2026 the monthly count was 250–290; in October it hit 1,069, roughly four times higher.
- ✓ Cross-site scripting (XSS) makes up 41% of all issues and missing authorization checks 23%. Over the past year, missing authorization grew to nearly 30%.
- ✓ Three things to do today: update your plugins, delete the ones you don't use, and replace plugins that haven't been updated in two years.

## What we looked at

Plugins add features to WordPress: contact forms, backups, SEO, caching. When a weakness (vulnerability) is found in a plugin, every site running a vulnerable version becomes a target at the same time.

We pulled the top 3,000 plugins by active installs from the official WordPress.org directory and matched them against the vulnerabilities recorded in Wordfence Intelligence, a database that specializes in WordPress. Even plugin number 3,000 runs on more than 5,000 sites. All figures are as of November 24, 2026.

2,088 plugins (≈70%)

Have at least one disclosed vulnerability. 15,766 vulnerabilities in total.

124 plugins (4.1%)

Have a vulnerability with no fixed version yet (146 vulnerabilities).

5,708 vulnerabilities

Disclosed in the last 12 months: 36% of everything on record.

These are all vulnerabilities ever disclosed. Most affect only older versions and were fixed long ago. Whether your site is exposed today depends on the versions you run.

## Seven in ten popular plugins have had a vulnerability

The more widely a plugin is used, the more likely it has a vulnerability on record. Of the 67 plugins with 1 million+ installs, 63 (94%) do.

Share of plugins with at least one disclosed vulnerability, by install base

| Active installs | Plugins with a vulnerability |
| --- | --- |
| 1M+ (67 plugins) | 63 (94%) |
| 100k–1M (391) | 329 (84%) |
| 10k–100k (1,690) | 1,197 (71%) |
| 5k–10k (850) | 499 (59%) |

That doesn't mean popular plugins are dangerous. Widely used code gets more attention from researchers, so problems are found, disclosed and fixed. What matters is not the count but whether the version you run has an unfixed issue.

## 124 plugins have an unfixed vulnerability, mostly abandoned ones

124 plugins have a vulnerability with no fixed version recorded. None of the 1M+ plugins are in that group, and only 4 (1.0%) of those with 100k–1M installs.

Share of plugins with an unfixed vulnerability

| Group | Plugins with an unfixed vulnerability |
| --- | --- |
| 1M+ installs | 0 (0%) |
| 100k–1M | 4 (1.0%) |
| 10k–100k | 82 (4.9%) |
| 5k–10k | 38 (4.5%) |
| Not updated in 2+ years (301) | 24 (8.0%) |
| Updated within 2 years (2,697) | 100 (3.7%) |

The last two rows split plugins by the “Last updated” date on WordPress.org, relative to November 24, 2026.

Plugins that haven't been updated in over two years are about twice as likely to carry an unfixed vulnerability. When an author stops maintaining a plugin, new problems tend to stay open.

For the 146 unfixed vulnerabilities, the median time since disclosure is 189 days, and 47 have been open for more than a year. If something hasn't been fixed in six months, it may never be. That is the time to look for a maintained alternative.

We deliberately don't list the plugins with unfixed vulnerabilities here: a ranked list of issues with no fix mainly helps attackers. You can check any plugin you use, one at a time, in our plugin vulnerability database.

## Severity: one in four is High or Critical

Each vulnerability carries a CVSS score from 0 to 10. We grouped Wordfence's scores into four levels: Critical (9.0+), High (7.0–8.9), Medium (4.0–6.9) and Low (below 4.0).

Severity of all 15,766 disclosed vulnerabilities

| Severity | Count |
| --- | --- |
| Critical (9.0+) | 648 (4.1%) |
| High (7.0–8.9) | 3,163 (20.1%) |
| Medium (4.0–6.9) | 11,837 (75.1%) |
| Low (<4.0) | 118 (0.7%) |

High and Critical together account for 3,811 issues (24.2%). The share is about the same for the last 12 months (26.1%: 134 Critical and 1,355 High). Among the 146 unfixed issues: 2 Critical, 23 High, 120 Medium and 1 Low.

Medium is not the same as safe. A flaw that needs a logged-in subscriber account scores lower, but if your site lets anyone register, anyone can use it.

## The most common types of plugin vulnerability

We classified each vulnerability by its title and weakness category (CWE). Cross-site scripting, where an attacker plants a script that runs in visitors' browsers, leads by a wide margin.

Types of all 15,766 disclosed vulnerabilities (top 8)

| Type | Count |
| --- | --- |
| Cross-site scripting (XSS) | 6,511 (41.3%) |
| Missing authorization | 3,574 (22.7%) |
| Cross-site request forgery (CSRF) | 1,260 (8.0%) |
| SQL injection | 943 (6.0%) |
| Information disclosure | 669 (4.2%) |
| Arbitrary file read or deletion | 492 (3.1%) |
| PHP object injection | 344 (2.2%) |
| Privilege escalation | 284 (1.8%) |

Also: arbitrary file upload 283, remote code execution 199, SSRF 199, open redirect 68, other 940.

| Type | All time | Last 12 months |
| --- | --- | --- |
| Cross-site scripting (XSS) | 41.3% | 35.1% |
| Missing authorization | 22.7% | 29.5% |
| SQL injection | 6.0% | 6.3% |
| Cross-site request forgery (CSRF) | 8.0% | 2.8% |
| Privilege escalation | 1.8% | 3.2% |

Missing authorization means an action that should require a login or admin rights can be done without that check, so settings can be changed or data read by the wrong people. Its share grew noticeably over the past year.

## 5,708 disclosures in 12 months, with a sharp rise since summer

Vulnerabilities disclosed per month in the top 3,000 plugins

| Month disclosed | Count |
| --- | --- |
| Dec 2025 | 271 |
| Jan 2026 | 269 |
| Feb 2026 | 272 |
| Mar 2026 | 256 |
| Apr 2026 | 291 |
| May 2026 | 249 |
| Jun 2026 | 399 |
| Jul 2026 | 518 |
| Aug 2026 | 618 |
| Sep 2026 | 797 |
| Oct 2026 | 1,069 |
| Nov 2026 (to the 24th) | 666 |

By year: 1,927 in 2023, 3,048 in 2024, 2,091 in 2025, and 5,400 in 2026 through November 24, already more than any previous year.

The data alone can't tell us why. More researchers and better tooling mean more disclosures; it doesn't necessarily mean four times as many attacks. What it does mean is more update notices. Updating once a month in a batch is increasingly not enough.

## The most popular plugins get fixed fast

These are the ten most-installed plugins that had a High or Critical vulnerability disclosed in the past 12 months. All ten have released fixes. If you are on the latest version, you are not affected by these issues.

| Rank | Plugin | Active installs | High/Critical (12 months) | Status |
| --- | --- | --- | --- | --- |
| #1 | Elementor | 10M+ | 2 (max 8.8) | Fixed |
| #3 | Contact Form 7 | 10M+ | 1 (max 9.8) | Fixed |
| #5 | LiteSpeed Cache | 7M+ | 5 (max 8.2) | Fixed |
| #6 | WooCommerce | 7M+ | 1 (max 7.5) | Fixed |
| #9 | WPForms Lite | 5M+ | 1 (max 7.2) | Fixed |
| #11 | All-in-One WP Migration | 5M+ | 2 (max 8.8) | Fixed |
| #13 | Rank Math SEO | 4M+ | 4 (max 8.8) | Fixed |
| #14 | UpdraftPlus | 4M+ | 3 (max 9.8) | Fixed |
| #17 | Jetpack | 3M+ | 2 (max 7.2) | Fixed |
| #18 | Really Simple Security | 3M+ | 2 (max 8.8) | Fixed |

Being on this list is a sign of active maintenance, not a reason to uninstall. Just make sure updates aren't paused. Click a plugin to see the affected and fixed versions.

## What to do today

1. 1

Update your plugins

In the WordPress dashboard, open Plugins and update anything marked “There is a new version available”. Click “Enable auto-updates” on the same screen so it happens automatically next time. Take a backup first.
2. 2

Delete plugins you don't use

Deactivated plugins can still be attacked if their files remain on the server. Delete them, don't just deactivate them.
3. 3

Review plugins not updated in two years

Check “Last updated” on each plugin's WordPress.org page. If it's over two years ago, plan a move to a maintained alternative.
4. 4

Check your whole site for free

Your first in-depth scan is free: we check your site from the outside, including known WordPress vulnerabilities, and tell you how to fix what we find. No payment details needed.
5. 5

Get alerts for the plugins you use

Find your plugins in the plugin vulnerability database and sign up for email alerts on each page. It's free.

If an agency maintains your site, send them this page and ask two questions: are auto-updates on, and are there deactivated plugins left on the server? Security Ready Standard reads your plugin and theme versions and matches them against new vulnerabilities every day.

## Methodology

- Data date: November 24, 2026.
- Plugins: the top 3,000 by active installs from the WordPress.org API (browse=popular). Two duplicates at page boundaries were removed, leaving 2,998. The smallest has 5,000+ active installs. Install counts are the rounded figures WordPress.org publishes.
- Vulnerabilities: Wordfence Intelligence production feed, imported daily. Records split by version range, and records duplicated before and after a CVE ID was assigned, were counted once.
- Unfixed: no patched version recorded by Wordfence. Some may already be fixed by the author but not yet reflected in the data.
- Severity: Wordfence's CVSS score, grouped as Critical 9.0+, High 7.0–8.9, Medium 4.0–6.9, Low below 4.0.
- Type: one category per vulnerability, matched from its title and CWE name; anything unmatched is “other”.
- Last 12 months: disclosed between November 24, 2025 and November 24, 2026.
- Time to fix: the data has no fix dates, so we did not calculate time from disclosure to fix. Instead we measured how long the unfixed issues have been open.
- Not included: undisclosed issues, plugins outside the top 3,000, themes and WordPress core. Vulnerability counts are not counts of hacked sites.

## Data source and license

Vulnerability data: Wordfence Intelligence (Copyright Defiant, Inc.), used under the Wordfence Intelligence terms and conditions. Aggregated figures by Security Ready. Plugin names, active installs and popularity ranks: WordPress.org.

You are welcome to quote the figures and charts. Please credit “Security Ready research (data as of November 24, 2026; vulnerability data: Wordfence Intelligence)” and link to this page.

## Frequently asked questions

Should I stop using plugins that have had vulnerabilities?

No. Popular plugins get more scrutiny, and problems are usually fixed quickly. What matters is running the latest version and avoiding plugins with unfixed issues.

How do I know if a plugin I use has an unfixed vulnerability?

Search for it in our plugin vulnerability database. Each page shows whether each issue is fixed and in which version.

What should I do about a plugin with no fix?

Ask whether you really need it. If not, delete it. If you do, switch to a maintained plugin with the same feature, and in the meantime ask your developer whether the affected feature can be turned off.

Why did disclosures jump in late 2026?

The data doesn't say. More researchers and better tools lead to more disclosures. It doesn't necessarily mean more attacks, but it does make prompt updating more important than ever.

Will you repeat this research?

Yes. We plan to recount every month with the same method and publish a new page. Past editions stay unchanged.

Can I use these numbers in my own article or slides?

Yes. Credit “Security Ready research (data as of November 24, 2026; vulnerability data: Wordfence Intelligence)” and link to this page.

Last reviewed: November 24, 2026 · Written by KazLinks Inc., the operator of Security Ready
