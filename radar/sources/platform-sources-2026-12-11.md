# Platform and directory sources, read 2026-12-11

His list, read one by one as public pages: no account made on any of them, nothing registered, no request sent to a
programme host. Every row was read on 2026-12-11 unless the row says otherwise.

**What this file is not.** It is not a programme record. A programme gets `programmes/<slug>/scope.json` when its own
page states a scope; these are the places programmes are found. None of them is approved for live traffic, and a row
here authorises nothing.

**What "added to the radar" means, exactly.** `radar/radar_board.py` has one input, `programmes/*/scope.json`. There is
no source registry that any script fetches, so nothing here is polled automatically and no fetch route is wired into a
programme. This file is the inventory a lane reads by hand before it opens a new target, and the fetch route column says
what that lane would fetch. If a later lane wants these fetched on a schedule, that is a new script and a new decision,
not a config change.

## The sources

| Source | What it is | Programme list readable without an account | Machine-readable route | Adds programmes the estate does not already cover | Account needed | Read |
| --- | --- | --- | --- | --- | --- | --- |
| HackenProof, https://hackenproof.com/programs | Platform. 400+ programmes, crypto and web3 heavy; each row carries "Up to: $X", started and last-updated dates, submission count and amount paid | Yes. Server-rendered HTML, the whole list on one page | None documented. No public JSON or CSV found, and bbscope does not cover it | Yes. `_ingest/` covers four platforms and HackenProof is not one of them, and `_shared/MONEY-RAIL.md` carries no HackenProof row, so both the programmes and the Egypt payout question are open | No to read; yes to file | 2026-12-11 |
| Cantina, https://cantina.xyz/competitions | Platform. Audit competitions, web3 heavy, time-boxed; the list read showed two recent ones already ended (Morpho Midnight Adapter, $400,000; Revert v4lend, $50,000) | Yes, for the competitions list | None documented. Server-rendered HTML | Yes, and it is the only source here that adds a *format*: a fixed-window competition with a published pot, which the estate has no lane for | No to read; yes to take part | 2026-12-11 |
| HexBrain, https://hexbrainai.com/ | **Not a programme source.** A map of 15,316 publicly disclosed HackerOne reports across 430 programmes, plus a payload library, a bypass library, CVE checks and each programme's known subdomains | Yes, but it lists no scopes. Its own words: "A subdomain listed for a program is not a statement of scope" | Documented and good: REST and MCP at `https://hexbrainai.com/api/mcp`, one tool per call. Open with no key at all: `https://hexbrainai.com/report/<id>.json`, `/report/<id>.md`, `/feed` (Atom, filterable by programme or class), `/sitemap.xml` | No. It adds no programme. It adds evidence: what a programme has already paid for, which class paid, and a test plan per class. That is duplicate-screening material for `programmes/DUP-PLAN.md` | Yes for the API: a free key from a Google sign-in. The four open routes above need none | 2026-12-11 |
| KrazePlanet Programs, https://programs.krazeplanet.com/ | Directory of public programmes from HackerOne, Bugcrowd, Intigriti, YesWeHack, OpenBugBounty and self-hosted programmes, with in-scope and out-of-scope assets per programme. Says it is built from the open-source rix4uni/scope repository and refreshed frequently | The page loads, but its table is filled client-side: the fetch returned the column headings and no rows | Yes, and this is the useful part: https://github.com/rix4uni/scope, public, no key, plain files per programme (`newdata_inscope_domains.txt` and per-programme JSON). https://github.com/KrazePlanet/KrazePlanetPrograms is the directory's own data repo | Yes. OpenBugBounty and self-hosted programmes, neither of which the estate reads today | No | 2026-12-11 |
| bbscope, https://github.com/sw33tLie/bbscope and https://bbscope.com | Tool plus a hosted list. Aggregates public scopes from HackerOne, Bugcrowd, Intigriti, YesWeHack and Immunefi | Yes for public programmes. Its own README: API credentials are needed "for private programs" | Yes, the best on this list: the CLI polls each platform and prints plain text, JSON or CSV; bbscope.com republishes the public scopes hourly | No new platform. The estate already pulls all four of those platforms' public scopes into hashed JSONL snapshots (`_ingest/`, latest 2026-12-11T06:57), so bbscope is a second route to coverage the tree already has, not a gap filled | No for public scopes; credentials only for private ones | 2026-12-11 |
| bbradar.io, https://bbradar.io/ | Aggregator of the newest public programmes and VDPs across platforms, with a snapshot stamp on the page ("As of 11 Dec 2026, 16:56 UTC") | Yes. Server-rendered HTML, one page of recent programmes with dates | None documented. Server-rendered HTML only | Yes at the margin: it surfaces programmes the day they go public, including VDPs. It duplicates the platforms for anything older | No | 2026-12-11 |
| Bug Bounty Directory, https://bugbountydirectory.com/ | Aggregator of public bug bounty programmes and responsible-disclosure programmes, each tagged Web2 / Desktop / Mobile | Yes. Server-rendered HTML list | None documented | Partly. It reaches VDPs and smaller programmes the big platforms do not list; it overlaps the other directories | No | 2026-12-11 |
| disclose.io directory, https://directory.disclose.io/ | Directory of vulnerability disclosure and bug bounty programmes built from `security.txt` and published policies, with a maturity score per organisation (L0 Not Present to L5 Full Safe Harbor + CVD) | Yes. Server-rendered table, thousands of organisations, alphabetical | None documented on the page | Yes, and in a shape the estate has no source for: `security.txt`-derived policies with a contact per organisation. **Most rows are L1 Contact Only, which is a contact address, not a permission to test.** Only L2 and above name a policy | No | 2026-12-11 |
| bugbase.ai, https://bugbase.ai/programs | Platform | **Could not be read.** The fetch returned `CRAWL_EMPTY_CONTENT`: the page renders nothing without a browser | Unknown | Unknown until it is read | Unknown | 2026-12-11 |
| bugv.io, https://www.bugv.io/business/bug-bounty-program | Platform. The URL he sent is the business-side marketing page: it sells running a programme, and lists no programme | No. There is no programme list on that page | None | Unknown. The researcher-facing list is somewhere else on the site and was not found from this page | Unknown | 2026-12-11 |
| Micro0x00/Bug-Bounty-Platforms, https://github.com/Micro0x00/Bug-Bounty-Platforms | A README list of about 21 platforms (Opire, YesWeHack, Antihack.me, Bughunt.com.br, Bugbounty Japan, inspective/Cesppa, Bug Bounty Saudia, BUG V, Bugbase, Cobalt, Detectify, Yogosha, WhiteHub, Synack, REDSTORM, Intigriti, hunter.dev, pentabug, Hackenproof, Epic bounties, coder bounty). Redirects to `lucky0luke/Bug-Bounty-Platforms` | Yes, as a list of platform names | The raw README over git; every link in it is a "Here" placeholder rather than an address | No programmes. It is a leads index for *platforms*: names the estate does not read (Cobalt, Yogosha, Synack, WhiteHub, YesWeHack, Opire, Antihack.me) and does not rank or date any of them | No | 2026-12-11 |

## What this list changes, and what it does not

- **One platform is worth a real decision: HackenProof.** 400+ programmes, paid figures per row, crypto-heavy, and the
  only item on this list whose programmes the tree does not already ingest. It needs his word before a lane opens
  anything; it is not approved by being listed here.
- **KrazePlanet and bbscope are routes, not platforms.** Neither has to be trusted: KrazePlanet is rix4uni/scope with a
  search box, and rix4uni/scope is the file set a lane would read directly. bbscope reads the same four platforms'
  public APIs that `_ingest/fetch_scope.py` already reads every day.
- **HexBrain is the only source here that helps before a target is opened**, because it answers what a programme has
  already paid for and by which class. It needs a Google sign-in for its API; the four open routes need nothing.
- **Two pages were not read at all** (bugbase.ai, and bugv.io's list which the URL he sent does not contain). They are
  recorded as unread rather than filled in.
- **No account was created anywhere.** Every row says what an account would buy and nothing was registered.

## His own tree already answers most of these questions. Cite these files; do not write another inventory.

Written 2026-12-11 after he said he already holds a lot of platform comparisons on GitHub. He does. This table is the
index of them, and it is the first thing a lane should read before it opens a new source.

| The question | Where the answer already is | What it covers | Read |
| --- | --- | --- | --- |
| Can an Egypt resident actually be paid by this platform? | `bounty-targets/_shared/MONEY-RAIL.md` | Six platforms - HackerOne, Bugcrowd, Intigriti, YesWeHack, Wordfence, Patchstack - one row each: methods offered, whether an Egyptian bank can receive, Payoneer, tax form and withholding, minimum payout, what must be done after acceptance and before the first payment, and whether the route is proven. Ends with the PayPal-Egypt condition and a list of what would settle each open point | 2026-12-06 |
| How big is each platform and what does it pay? | `Tawffik/radar-data`: `census/market.md` | Open and paying programme counts with the median top reward: HackerOne 450 / 220 at $8,000; Bugcrowd 470 / 267 at $3,500; Intigriti 193 / 109 at $4,900; YesWeHack 51 / 49 at $3,300. Source named per figure (bugbounty.fyi/platforms). Also the Wordfence crowding numbers | 2026-12-02 |
| Does this specific programme accept a researcher in Egypt? | `bounty-targets/_shared/egypt-bug-bounty-programmes-2026-12-01.md` | Eight programmes read one by one from their own pages, each cell marked VERIFIED or UNVERIFIED, then a pass / hold / closed verdict against a stated bar | 2026-12-01 |
| Which programme is worth an hour, by money per submission? | `bounty-targets/_knowledge/economics/PROGRAMMES.md` | "Programme quality, not programme size": total paid divided by reports received, with the four known errors in that metric stated on its face | 2026-12-07 |
| What is in each platform's public scope right now? | `bounty-targets/_ingest/` and `_ingest/fetch_scope.py` | HackerOne, Bugcrowd, Intigriti and YesWeHack pulled into hashed JSONL snapshots on a 24h cadence; latest snapshots all `20261211T0657`. The record contract is `_ingest/INDEX.md`. This is the machine route for four of the platforms this file discusses | live |
| Which target, and is Egypt named for it? | `Tawffik/radar-data`: `census/next10.csv` | Ten ranked targets with `payout_range`, `dup_risk` and an `egypt_eligibility` column that says "Bugcrowd unverified" where it is unverified rather than guessing | 2026-12-05 |
| Which account do we already hold, and does it work? | `bounty-targets/_shared/ACCOUNTS.md` | One row per platform account: handle, what it entitles, status with the date, and the mailbox the platform writes to | 2026-12-06 |
| Has this programme actually paid anyone? | `bounty-targets/_shared/SENTIMENT-2026-12-06.md` | Per-programme payment evidence and researcher sentiment, with the source URL per row | 2026-12-06 |

Two corrections to the table above, both from reading his tree after writing it:

- **YesWeHack is not a gap.** The first version of this file said bbscope was the only route to YesWeHack because the
  estate held no YesWeHack programme. It holds 48-50 YesWeHack records with daily snapshots, and the same for
  HackerOne, Bugcrowd and Intigriti. bbscope is a second route to the same four platforms.
- **The Egypt and payout question is already answered for the platforms he works**, and answered better than this file
  could: `_shared/MONEY-RAIL.md` has the rails, the minimums, the tax forms and the one condition that gates three of
  them. Nothing in this file should restate it.

## Still genuinely unknown, after reading his tree

- **Egypt eligibility and payout rails for every platform on this list.** `MONEY-RAIL.md` covers six platforms and none
  of them is HackenProof, Cantina, Bugbase, Bugv, or any of the twenty-odd names in the Micro0x00 list (Antihack.me,
  Bughunt.com.br, Bug Bounty Saudia, WhiteHub, pentabug, hunter.dev, REDSTORM, Opire, Coder Bounty, Bugbounty Japan,
  inspective/Cesppa). For those, whether a Cairo-based researcher can be paid is unread, not unknown-because-nobody-
  looked: nobody has looked.
- **Signup friction, as a comparable number.** Nothing rates it. `_shared/ACCOUNTS.md` records which accounts exist and
  whether sign-in currently works - Intigriti is blocked on an authenticator code with no TOTP secret stored, which is
  friction evidence for that account rather than a platform comparison.
- **Scope size for HackenProof and Cantina.** Programme counts are published (400+ and a short competitions list); the
  number of in-scope assets behind them is not measured, and neither has a `_ingest` snapshot.
- **Whether bbscope's public polling needs any credential in practice.** Its README says credentials are for private
  programmes. Not tried, because registering anywhere was out of scope tonight.
