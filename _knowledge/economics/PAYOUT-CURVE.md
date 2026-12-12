# The payout curve by class

What a class pays, read from the payer's own tables. Range and median, not the top of the band.

**Read 2026-12-07.** Ten programmes, four platforms. The first finding is structural and it decides how the rest of the
file has to be read: **only three of the ten price by class at all.** The other seven price by CVSS severity, by install
count, or by asset tier, and the class only reaches the price through the severity a reviewer assigns. That mapping is
judgement and is marked `J` wherever a row depends on it.

## 1. Which programmes price by class

| Programme | Pricing axis | Class-priced? |
| --- | --- | --- |
| Google VRP | class (S0, S2a-c, C0, C1a-c) x asset tier | **yes** |
| Apple Security Bounty | class and outcome, as a maximum per category | **yes** |
| Wordfence | class decides eligibility and severity | **yes** |
| Patchstack | active installs, x2 for unauthenticated | no: class-neutral, auth-prerequisite multiplier |
| GitLab | CVSS severity, by asset | no |
| Shopify | CVSS severity, by asset | no |
| OKX / OKG | CVSS severity | no |
| Bugcrowd Mattermost | P1 to P4 priority | no |
| Bugcrowd Cloudinary | P1 to P4, by asset group | no |
| Bugcrowd Aiven | P1 to P4, by service tier | no |
| Intigriti Superdrug | CVSS severity x asset Tier 1 to 5 | no |

The consequence: on seven of these, "what does an IDOR pay" has no answer on the page. What it has is "what does a medium
pay", and the class enters only through the severity. That is why the class curve in section 4 is built from severity
prices plus a stated assumption, and why it is labelled an estimate.

## 2. The class-priced tables, as published

### Google VRP (E1)

Standard reward before the quality multiplier, which is 0.8x, 1x or 1.2x and capped at $5,000. Columns are asset tiers:
T0/T1 domains, normal Google applications (T2), acquisition T3a, other acquisitions and sandboxes (T3b).

| Class (Google's code) | What it covers | T0/T1 | T2 | T3a | T3b |
| --- | --- | --- | --- | --- | --- |
| Remote code execution (S0) | command injection, deserialization, sandbox escapes | $101,010 | $75,000 | $10,000 | $1,337 to $5,000 |
| Logic flaw, Information Tier 0 or Critical Actions (S2a) | direct object reference, remote user impersonation | $50,000 | $31,337 | $5,000 | $500 |
| Logic flaw, Information Tier 1 or Impactful Actions (S2b) | direct object reference, remote user impersonation | $31,337 | $13,337 | $2,500 | $500 |
| Logic flaw, Information Tier 2 or Moderate Actions (S2c) | direct object reference, remote user impersonation | $7,500 | $3,133.70 | $500 | $200 |
| Client-side code execution (C0) | XSS, mobile code execution | $20,000 | $10,000 | $500 | $200 |
| State-changing, IT0 or Critical (C1a) | CSRF, XSLeaks, clickjacking, privilege escalation | $15,000 | $7,500 | $500 | $200 |
| State-changing, IT1 or Impactful (C1b) | as above | $5,000 | $3,133.70 | $200 | $100 |
| State-changing, IT2 or Moderate (C1c) | as above | $1,337 | $1,337 | $100 | $100 |

Two things this table does that the others do not. It prices the **impact of the object** rather than the class alone: the
same direct object reference is $500 to $50,000 depending on what the object is. And it has no separate line for SQL
injection or SSRF: those land under the logic-flaw or RCE row depending on what they reach. Google's own worked examples
put an IDOR on a normal `*.google.com` that exfiltrates a saved address at $13,337 (T2, S2b) and a chat IDOR that reveals
only a message count at $7,500 after a downgrade.

### Apple Security Bounty (E2)

Every figure is a **maximum** for the category, not an average. Apple states rewards are determined by the outcome
demonstrated, with Target Flags where indicated.

| Class | Maximum |
| --- | --- |
| Network attack, no user interaction, to kernel | $2,000,000 |
| Network attack, no user interaction, to user space | $350,000 |
| Network attack with user interaction, to kernel | $1,000,000 |
| Browser attack to kernel | $1,000,000 |
| WebContent sandbox escape | $300,000 |
| App sandbox escape to kernel | $500,000 |
| App sandbox escape to user data | $100,000 |
| Unauthorized access to iCloud account data on Apple servers | $1,000,000 |
| Remote code execution (command injection, deserialization, XXE) | $100,000 |
| Unrestricted file system or database access (unsandboxed XXE, SQL injection) | $50,000 |
| Logic flaw leaking or bypassing significant controls (IDOR, impersonation, ATO, privesc, SSRF, traversal, smuggling) | $50,000 |
| XSS, CSRF, HTML injection, write-access when prohibited | $40,000 |
| Generalized access control leading to PII exposure | $30,000 |
| Domain and subdomain takeover | $5,000 |

The class that matters for us is one row: **IDOR, impersonation, account takeover, privilege escalation and SSRF are all
in the same $50,000 bucket.** Apple does not separate the read from the chain at the platform level. It separates them by
what the attacker ends with, and the iCloud line is the one that pays $1,000,000.

### Wordfence (E3)

Wordfence is the only programme here where the class decides whether the report is **in scope at all**, and at how few
installs.

| Class group | Eligibility | What it pays |
| --- | --- | --- |
| High Threat: arbitrary PHP file upload, read or delete, arbitrary options update, RCE, authentication bypass to admin, privilege escalation to admin | in scope at **25+ active installs** | top of the Hall of Fame is $15,600; ceiling $31,200 Standard, $32,760 at the 1337 tier |
| Common and Dangerous: stored XSS, SQL injection | in scope at **500+ active installs** | SQL injection actual awards: $5,500, $5,761. Stored XSS actual award: $4,224 |
| Everything else | 50,000 installs (Standard), 10,000 (Resourceful), 500 (1337) | depends on the class and the install count |
| Missing authorization without a consequential confidentiality, integrity or availability impact; CSRF; IDOR; business logic including payment and pricing abuse | **out of scope** | $0 |

The Hall of Fame is twenty real awards with the class in the title. Sorted by class, from those twenty (E3):

| Class in the award | Awards | Amounts |
| --- | --- | --- |
| Arbitrary file upload, read or delete | 7 | $15,600, $8,100, $4,914, $4,290, $4,050, $3,726, $3,600 |
| Authentication bypass, privilege escalation or ATO | 6 | $7,800, $6,436, $5,200, $4,125, $4,095, $3,900 |
| SQL injection | 2 | $5,761, $5,500 |
| XSS | 1 | $4,224 |
| Sensitive information exposure | 1 | $4,150 |
| SSRF (missing authorization to SSRF) | 1 | $3,971 |
| PHP object injection to RCE | 1 | $4,998 |
| RCE | 1 | $4,290 |

**This is a censored sample.** It is the top twenty of 10,933 published submissions, so its median (about $4,150) is the
median of Wordfence's best awards, not the median award. The all-time figure that does describe the whole programme is
$1,114,443 paid across 10,933 published submissions, which is **$101.93 per submission** (E3).

## 3. What each severity actually paid, at the programmes that price by severity

Averages where the programme publishes an average, bands where it publishes only a band.

| Programme | Low | Medium | High | Critical | Read |
| --- | --- | --- | --- | --- | --- |
| GitLab | avg $602 | avg $1,385 | avg $10,589 | avg $31,892 | 2026-12-07, E7. The rewards summary itself is dated 22 Nov 2021 |
| Shopify | avg $605 | avg $3,956 | avg $24,100 | avg $134,797 | 2026-12-07, E9. Bands $500-1,000 / $1,000-14,000 / $14,000-50,000 / $50,000-200,000 |
| OKX | avg $401 | avg $644 | avg $2,407 | avg $5,000 | 2026-12-07, E10. Bounty updated 7 Oct 2026. Bands $50-600 / $600-2,000 / $2,000-5,000 / $5,000-30,000, plus a discretionary $30,000-1,000,000 Extreme tier |
| Mattermost (Bugcrowd) | P4 $150 | P3 $300 | P2 $750 | P1 $2,000 | 2026-12-07, E15. Bands, not averages. Average payout $329.41 |
| Cloudinary (Bugcrowd) | P4 $0-500 | P3 $500-2,000 | P2 $2,000-4,000 | P1 $7,000 | 2026-12-07, E16. A second asset group on the same page pays P1 $500-1,000 and P2 $0-500 |
| Aiven (Bugcrowd), Database Tier 1 | P4 $660-990 | P3 $1,650-4,620 | P2 $5,280-13,200 | P1 $16,500-23,100 | 2026-12-07, E17. Tier 2 pays roughly 60% of Tier 1 |
| Superdrug (Intigriti) | severity by CVSS x asset Tier 1-5 | | | | 2026-12-07, E14. No amounts on the page; the programme's average payout is $780 across 49 accepted submissions |
| Patchstack | by active installs: 1K+ $125 / $250, 10K+ $300 / $600, 100K+ $1,300 / $2,600, 15M+/core $16,500 / $33,000 | | | | 2026-12-07, E4. Second figure is the unauthenticated rate. No XP and no payout path below 500 installs, or when the prerequisite is an admin or super-admin role |

Note the shape of the Bugcrowd and Intigriti pages: a band is published per priority **per asset group**, so the same
priority pays differently on two services in one programme. Cloudinary's second group tops out at $1,000 where its first
tops out at $7,000. That is asset-tier pricing wearing a severity label, and it is the same mechanism as Google's T0 to
T3b columns.

## 4. The class curve

Built from the rows above. Each value is the programme's published average for the severity that class normally lands
at, or the midpoint of its band where only a band is published (`J`). The severity assumption is judgement, stated in
the class heading. The median is a **median of programme prices**, not of reports: it says what a class is worth if you
pick a programme at random from this spread.

### Authorization and object ownership: a single object read, no chain (scored Medium)

| Programme | Value | Kind | Basis |
| --- | --- | --- | --- |
| Mattermost | $300 | P3 band | V |
| OKX | $644 | medium average | V |
| Superdrug | $780 | average payout, all severities | V |
| Cloudinary | $1,250 | P3 midpoint ($500-2,000) | J |
| GitLab | $1,385 | medium average | V |
| Aiven (DB Tier 1) | $3,135 | P3 midpoint ($1,650-4,620) | J |
| Shopify | $3,956 | medium average | V |
| **Range** | **$300 to $3,956** | **13x** | |
| **Median** | **$1,250** | | |

Class-priced comparators: Patchstack $125 subscriber / $250 unauthenticated at 1K-5K installs; Google S2c $3,133.70 at T2;
Apple $50,000 maximum inside its logic-flaw row. Wordfence $0: IDOR and missing authorization without consequential
impact are out of scope by name.

### The same weakness as a chain that reaches an account (scored High)

| Programme | Value | Kind | Basis |
| --- | --- | --- | --- |
| Mattermost | $750 | P2 band | V |
| OKX | $2,407 | high average | V |
| Cloudinary | $7,000 | P1 band | V |
| GitLab | $10,589 | high average | V |
| Aiven (DB Tier 1) | $19,800 | P1 midpoint ($16,500-23,100) | J |
| Shopify | $24,100 | high average | V |
| **Range** | **$750 to $24,100** | **32x** | |
| **Median** | **$8,794.50** | | |

Class-priced comparators: Google S2a $31,337 at T2, $50,000 at T0/T1; Apple $50,000 maximum, and $1,000,000 for
unauthorized access to iCloud account data; Wordfence paid $7,800 for a missing authorization to account takeover
through unauthenticated email log disclosure.

### Injection (SQL injection, RCE), scored High

| Programme | Value | Kind | Basis |
| --- | --- | --- | --- |
| OKX | $2,407 | high average | V |
| GitLab | $10,589 | high average | V |
| Aiven (DB Tier 1) | $19,800 | P1 midpoint | J |
| Shopify | $24,100 | high average | V |
| **Range** | **$2,407 to $24,100** | **10x** | |
| **Median** | **$15,194.50** | | |

Class-priced comparators, all real awards: Wordfence SQL injection $5,500 and $5,761; RCE $4,290 and $4,998; arbitrary
file upload to RCE $15,600. Google S0 $101,010 at T0/T1, $75,000 at T2. Apple $100,000 maximum for RCE and $50,000 for
unsandboxed SQL injection.

### Business logic (pricing, payment, order state), scored Medium

| Programme | Value | Kind | Basis |
| --- | --- | --- | --- |
| Mattermost | $300 | P3 band | V |
| OKX | $644 | medium average | V |
| Cloudinary | $1,250 | P3 midpoint | J |
| GitLab | $1,385 | medium average | V |
| Aiven (DB Tier 1) | $3,135 | P3 midpoint | J |
| Shopify | $3,956 | medium average | V |
| **Range** | **$300 to $3,956** | **13x** | |
| **Median** | **$1,317.50** | | |

Class-priced comparators: **Patchstack $0** (rule 3.9 rejects payment tampering and order-status changes by name, and
our own five rejections are the proof in [OUR-RECORD.md](OUR-RECORD.md)); **Wordfence $0** (business logic including
payment and pricing abuse is out of scope); Google S2c $3,133.70 at T2 when the logic bypasses a security control;
Apple $50,000 maximum.

This is the widest class-priced spread in the file: **$0 to $50,000 for the same class**, decided entirely by whether the
payer treats a logic flaw as a security control bypass or as a status change.

### Session and authentication (token lifetime, session not invalidated, MFA)

| Programme | Value | Kind | Basis |
| --- | --- | --- | --- |
| OKX | $644 | medium average | V |
| GitLab | $1,385 | medium average | V |
| Shopify | $3,956 | medium average | V |
| **Range** | **$644 to $3,956** | **6x** | |
| **Median** | **$1,385** | | |

Class-priced comparators: **Superdrug $0**, because SD-EX-16 excludes "sessions not being invalidated" by name, and F12
was closed under it. Wordfence: in scope only as "authentication bypass to admin", which is a High Threat class at 25
installs, and the top actual award in that family is $5,200.

### SSRF

| Programme | Value | Kind | Basis |
| --- | --- | --- | --- |
| Cloudinary | $0 | external SSRF explicitly out of scope | V |
| Wordfence | $3,971 | actual award, W3 Total Cache, subscriber+ | V |
| GitLab | $10,589 | high average | V |
| Shopify | $24,100 | high average | V |
| **Range of the paying three** | **$3,971 to $24,100** | **6x** | |
| **Median of the paying three** | **$10,589** | | |

Thin. Four data points, one of them a single award, and two of the four are the severity assumption that an SSRF reaching
internal services scores High. Google prices no SSRF row; Apple folds it into the logic-flaw bucket.

## 5. The read versus the chain, per programme

The comparison that decides where hours go, on the same programme so the platform is held constant.

| Programme | Read (Medium) | Chain (High) | Multiplier |
| --- | --- | --- | --- |
| Mattermost | $300 | $750 | 2.5x |
| OKX | $644 | $2,407 | 3.7x |
| Shopify | $3,956 | $24,100 | 6.1x |
| Aiven (DB Tier 1) | $3,135 | $19,800 | 6.3x |
| GitLab | $1,385 | $10,589 | 7.6x |
| Google (T2) | $3,133.70 (S2c) | $31,337 (S2a) | 10x |
| Wordfence | $4,290 (file read) | $7,800 (ATO) | 1.8x |
| Apple | $50,000 maximum, one bucket | $50,000, or $1,000,000 for iCloud account data | 1x, or 20x |

**Median multiplier 6.1x.** The chain is worth roughly six times the read on the same programme, and the two programmes
where it is not (Wordfence, Apple) are the two that price by class and impact rather than by severity.

That is the arithmetic behind one sentence: converting a read into a chain is worth more than moving the same read to a
better-paying programme, and both are worth less than not filing at all on a programme where the class is excluded.

## 6. What is thin, and what would fix it

- **No platform publishes a class-level median across programmes.** Everything in section 4 is severity price plus a
  stated mapping. The mapping is the weakest link, and it is marked `J` on every row that depends on it.
- **Google and Apple price their own estate.** Their maxima are for Google's infrastructure and Apple's operating system.
  A $101,010 RCE is a Google RCE, not a ceiling available to a WordPress plugin.
- **The Wordfence Hall of Fame is a top-twenty list.** Its median is the median of the best awards. The all-time
  $101.93 per submission is the only figure that describes the whole programme.
- **HackerOne does not publish per-weakness amounts.** Its Hacktivity shows individual disclosed reports with amounts,
  but the pages render client-side and could not be read here. A sample of disclosed reports by weakness, with amounts,
  is the missing dataset, and it is the one thing that would turn section 4 from an estimate into a measurement.
- **The published averages are stale in two places.** GitLab's severity summary is dated 22 Nov 2021 and its critical
  average has moved since (this read shows $31,892 where the money map of 2026-12-06 recorded $29,685). Treat any
  severity average older than a year as a shape, not a number.
- **Patchstack's own two pages disagree.** The all-time leaderboard states $457,285 in all-time payouts; the December
  leaderboard states $559,435, same site, same day. A $102,150 gap. Do not quote either as precise.
