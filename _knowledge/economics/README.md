# economics - what the payer's own table pays

The third axis. The stack files say what we attack, the class files say what kind of weakness, and this one says what
the payer's own table pays for it, what a submission is worth before it is accepted, and what our own record has
actually earned.

It sits beside the primitive library for the same reason the primitive library sits above `programmes/`: a price that
lives inside one programme's folder dies when that folder is archived, and the next lane then re-reads the same page and
gets a different number. Every number here carries the page it came from and the date it was read.

**Built 2026-12-07.** Every external figure in this directory was read on that date unless the row says otherwise.

## The four files

| File | What it answers |
| --- | --- |
| [PAYOUT-CURVE.md](PAYOUT-CURVE.md) | What each class pays, at which kind of programme, with the range and the median rather than the top of the band |
| [PROGRAMMES.md](PROGRAMMES.md) | Which programmes pay per submission, triage in days, and are worth entering, and which ones to stop reading |
| [OUR-RECORD.md](OUR-RECORD.md) | What our eleven answered filings say about the classes we chose, with the arithmetic |
| [EFFORT.md](EFFORT.md) | What one accepted report costs in hours, by class, where anything supports an estimate at all |
| [SOURCES.md](SOURCES.md) | The `E` register: every page, the date read, the grade, and what it supports |

## The rule for a price

A price is a number read from the payer's own page, with the date it was read. Anything else is a claim and is written
as one.

Four different numbers get called "the bounty", and on the same programme they differ by an order of magnitude. Every
row here names which one it is:

| Kind of number | What it is | Why it misleads when swapped |
| --- | --- | --- |
| **Band** | The published min and max for a severity or a class | The max is a ceiling a handful of reports reach. GitLab's top band is $20,000 to $35,000 and its average critical bounty is $31,892, but its average across all paid reports is $1,000 to $1,370 |
| **Average bounty** | Mean paid amount per paid report, by severity | Says nothing about how many submissions never become paid reports. Shopify's average medium bounty is $3,956 against 56.23% of resolved reports; the same page's dollars per submission is $650 |
| **Average payout** | Mean paid amount per rewarded report, last 3 months (Bugcrowd's form) | Aiven's $4,469.20 is real and is per rewarded report only. It says nothing about the rejection rate, which Bugcrowd does not publish |
| **Dollars per submission** | Total paid in a period divided by reports received in that period | The closest thing to expected value per submission, and still an estimate: payment lags receipt, and the mix of classes inside it is unknown |

**A class is only priced where the payer prices it.** Three of the ten programmes below price by class at all. The rest
price by CVSS severity, by install count, or by asset tier, and the class only matters through the severity a reviewer
gives it. Where a row needs that mapping it is marked `J` and says what it assumed.

## The row

| Column | What it means |
| --- | --- |
| `Claim` | the sentence the row supports |
| `Number` | the figure, with the kind of number named (band, average bounty, average payout, dollars per submission) |
| `Basis` | `V` read from the payer's own page, `O` one organisation's published claim nobody independent checked, `J` judgement or arithmetic on top of published figures |
| `Source` | the `E` key in [SOURCES.md](SOURCES.md), which carries the URL and the date read |

An `E` key is not a citation by itself. The register is.

## What this axis does not cover

- **No invented averages.** Where the public record cannot support a number, the row says `thin` and gives what is
  known. A fabricated bounty average is worse than a missing row: it sends hours to a programme that never paid it.
- **No researcher earnings.** Platforms publish what they paid, not what a person kept. Time spent per report is not
  published anywhere, which is why [EFFORT.md](EFFORT.md) is mostly our own measurement.
- **No programme-specific scope.** What is in scope for a programme stays in `programmes/<slug>/`, and this directory
  never widens it.

## The three findings, in one place

1. **The programme matters more than the class.** The same medium-severity object read pays $300 at one programme and
   $3,956 at another, a 13x spread, while the same programme pays 6x to 7x more for the chain than for the read. We have
   spent three months choosing classes and have never written down which programme we were choosing them on.
2. **A submission is worth about $50 before it is accepted.** Across eight programmes with published counts, dollars
   paid divided by reports received runs from $12 (WordPress core) to $650 (Shopify), median $50.44. Our eleven answered
   filings earned $0, against a ceiling of about $2,500 if every one had been accepted at the average for its class.
3. **The classes we filed are the ones whose price is set by a significance rule.** Five of eleven were WordPress
   access-control or status-change reports at $125 to $250 a report, and four of those five were rejected under one
   clause that says a status change is not a loss. We have never filed an injection, an SSRF, a session finding or an
   account-takeover chain.
