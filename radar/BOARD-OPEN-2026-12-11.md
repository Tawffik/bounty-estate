# BOARD-OPEN - where he can file this month, ranked

Written 2026-12-11, 09:45-09:55 EET, beside `radar/BOARD.md`. That board ranks 32 programmes by what their
own scope page published, and it is correct on its own terms: it reads the scope page and nothing else. It
cannot see a closed channel, so a programme it puts at the top can be one nothing can be filed to. This file
is the same question asked from the other end: of the programmes whose scope we hold, which ones can a
submission actually reach this month, and on which of them can a new signup own something.

**What it is not.** Not a score, not a finding, not an authorisation. A row says a channel was checked on a
date and what the programme published. The programme's own policy still decides what may be touched.

## The change that rebuilt this board

His HackerOne account is blocked until 18 February 2027. All three trial reports are spent, support will not
attach reports manually, and the two pending Perlego invitations expire around 9 January 2027, so the two
dates do not overlap and the invitation route cannot work. Evidence: `_shared/ACCOUNTS.md`, HackerOne row,
re-read 2026-12-11 04:39-04:40 EET (`hackerone.com/settings/rewards_and_payments/payment_setup`,
`hackerone.com/bugs?subject=user&view=all`), plus the Perlego lane's live read 05:11-05:16 UTC today
(claim POST 422, support ticket #696805, block until 2027-02-18).

Two consequences the rest of this file depends on:

1. Every HackerOne programme is unfileable for over two months. They are listed at the bottom, dated, and
   not ranked.
2. Today's own shortlist is already stale on this point. `programmes/SHORTLIST-2026-12-11.md` puts Shopify
   (HackerOne) first and GitLab (HackerOne, and refused by rule 56) second. Both leave the list. Zoho, its
   third entry, is the one that survives, and its closing caveat says exactly that.

## The three gates a row has to pass, in this order

1. **The channel is open today.** Verified today by a signed-in read, or by a submission the programme
   accepted this month. A platform whose sign-in cannot be completed is closed however good its programmes.
2. **A new signup owns an object it can populate for free, and two accounts can sit in it.** This is his own
   rule, not ours: rule 89, `_shared/OWNER-RULES.md`, "A target that cannot be registered on and cannot
   yield two accounts is dropped and replaced". A row that fails it says so on its face.
3. **It pays, in the programme's own words, and the rail reaches him.** Rules 2 and 3: money is the only
   measure, and nothing counts unless it would be accepted and paid.

## The top three, and why each is on top

**1. Zoho, own portal (`bugbounty.zohocorp.com`).** The only channel verified open and working today. Signed
in at 09:48 EET as `Tawfik` on `kerollussoleman2@gmail.com`, the account shows 6 reports: 4 in Triage, 2
Informative, 0 reward, 0 closed. So submissions are being accepted and read, and nothing about the account
is blocked. It pays up to $3,000 for Critical, $800 High, $200 Medium, $50 Low, in USD by PayPal for
non-Indian participants, with review promised inside three days (`bugbounty.zohocorp.com/bb/info`, read
09:46 EET). No platform sits in between, so no trial quota and no Signal exists to be blocked on. The
tenant is documented: Zoho Desk Free gives three user licences (`zoho.com/desk/pricing`, read 04:41 EET in
today's shortlist), which is one organisation, three identities, and a department boundary to test across.

**2. Cloudinary, Bugcrowd.** The finding is finished and unfiled: `cloudinary-c1-submission-FINAL-v2.md`,
2,505 words, with the two-part recording, held since 08:27 today. It pays properly: 217 vulnerabilities
rewarded, average payout $3,750 over the last three months, P1 $7,000, P2 $2,000-4,000, P3 $500-2,000, with
IDOR and privilege escalation named in scope (`bugcrowd.com/engagements/cloudinary`, read 09:46 EET). The
tenant is unusual and good: the provisioning API hands out a cloud with its own API key and no account at
all, and the free plan allows three users on one account (`cloudinary.com/pricing`, read 04:41 EET), so a
new signup owns a cloud and can put two identities in it. It is second and not first for one reason only:
Bugcrowd's sign-in stops at an authenticator code that nobody has, which is a single human step, not a
structural block.

**3. Perlego, direct by email.** Not a platform row, and it belongs here because his two best Perlego
reports are sitting on a channel that pays nothing. Perlego's own VRP says, twice, that reports must go
direct: "Please note that we do not reward any submissions that aren't sent directly to
security@perlego.com" (`security.perlego.com/VRP.pdf`, read 09:46 EET). It pays directly, $1,000+ for
critical server-side, $100-1,000 for high authentication bypass, with stated response times of 2, 5, 10 and
15 working days by severity, and Egypt is not on its sanctions list. So the invitation block is not the end
of Perlego, it is the end of one route into Perlego.

## Platform account state, checked today

| Platform | What was checked today | What it returned | The record | Verdict |
| --- | --- | --- | --- | --- |
| Zoho (own portal) | Signed-in read of `bugbounty.zohocorp.com/bb/`, 09:48 EET | Signed in as `Tawfik`, `kerollussoleman2@gmail.com`: 6 reports, 4 Triage, 2 Informative, 0 reward. Latest: Zoho CRM note-attachment deletion, Zoho Desk cross-department attachment read (resubmission), both 30 Nov | `security@zohocorp.com` replied 2026-12-07 to ticket `## 16137664 ##` on the Desk report | **Open. The only channel with live submissions.** |
| Bugcrowd | Dashboard load on all four configs, 09:47 EET | Not signed in on any config; the dashboard redirects to `login.hackers.bugcrowd.com` | `_shared/ACCOUNTS.md`: verified and signed in 2026-12-06 03:16 EET, handle `TawfikSoliman`; password changed and account unlocked 2026-12-03 (three mails); the C1 lane hit the authenticator step today at 08:25 and stopped | **Open after one authenticator code from him.** ID verification is already done, because Bugcrowd requires it before any MBB submission and his 2026-12-05 Mattermost submission exists |
| Intigriti | `app.intigriti.com/researcher/dashboard`, 09:48 EET | Redirected to `login.intigriti.com/Account/Login`, email step only | `_shared/ACCOUNTS.md`: password accepted, authenticator step asks for a code and no TOTP secret is in the vault. Mailbox shows submissions alive (`We spotted some activity on one of your submissions`, 2026-12-08) | **Closed until he resets or completes MFA.** Nothing can be filed or answered on Superdrug, Capital.com or Intigriti itself |
| YesWeHack | `yeswehack.com/dashboard`, 09:48 EET | Not signed in (404 page, `LOGIN`/`REGISTER` in the header) | Activation mail `[YesWeHack] Activate your account`, 2026-03-26, to `tawfiksoleman77@gmail.com`. No KYC evidence in either mailbox | **Closed for now:** KYC is required before any report can be submitted, and each programme charges a submission cost in credits (`helpcenter.yeswehack.io`, read 09:46 EET) |
| Huntr | No account in either mailbox; platform read | Marketing only, to `tawfiksoleman77@gmail.com` | Huntr 2.0 FAQ, 2026-06-08: OSS programme stopped accepting submissions 2026-06-30 and locked 2026-07-31; it is now timed AI challenges with leaderboards | **No tenant to own, so it fails gate 2 by design.** Not a filing channel for this shape |
| Open Bug Bounty | No account in either mailbox | - | Non-profit project, no payment by either side; any bounty is a private agreement | **Fails gate 3.** No money exists to be paid |
| HackerOne | Record re-read 04:39-04:40 EET today | 4 reports, all OKG, all closed, 0 paid; reputation -5; no payment method, no tax form | Support ticket #696805: all three trial reports used, blocked to 2027-02-18 | **Closed until 2027-02-18** |

## The board

Ordered by what can be filed and paid this month, not by headline bounty. "In hand" is what exists today;
"gate" is what stops a filing right now.

| # | programme | channel | what a new signup owns | two accounts | pays, in its own words | in hand | gate today | source, date read |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Zoho (Desk, CRM, Books, all zoho.com products) | own portal, signed in | A Zoho organisation with three Desk user licences | Yes: three licences, plus a department boundary | Low $50 / Medium $200 / High $800 / Critical $3,000, USD by PayPal, review inside 3 days | 4 reports in Triage, 2 Informative | none | `bugbounty.zohocorp.com/bb/info` 09:46 EET; portal read 09:48 EET; `zoho.com/desk/pricing` 04:41 EET |
| 2 | Cloudinary | Bugcrowd | A cloud with its own API key from the provisioning API, no account needed; free plan allows 3 users | Yes: 3 users on one account | P1 $7,000, P2 $2,000-4,000, P3 $500-2,000; 217 rewarded; average payout $3,750 last 3 months | Final report + recording, 2,505 words | one Bugcrowd authenticator code | `bugcrowd.com/engagements/cloudinary` 09:46 EET; `cloudinary.com/pricing` 04:41 EET |
| 3 | Perlego | direct email to security@perlego.com | A Perlego account with its own library, notes and reading lists | Yes: two test accounts, and their VRP recommends a dedicated testing account | $1,000+ critical server-side, $100-1,000 high auth bypass, $50-100 moderate client-side | Two reports exist, but on HackerOne invitations, which their VRP says earn nothing | his word to send by email | `security.perlego.com/VRP.pdf` 09:46 EET |
| 4 | Vinted (`vinted-uab-mbb`) | Bugcrowd | A marketplace account owning its own listings, orders and messages | Yes: buyer and seller identities | P1 $3,800-8,000, P2 $1,200-3,000, P3 $200-500, P4 $75-150 | nothing built | one Bugcrowd authenticator code | `programmes/PROGRAMME-REGISTRY.md` (read 2026-12-09); two-account shape is judgement, not a citation |
| 5 | Aiven (`aiven-mbb-og`) | Bugcrowd | A free project with its own services | Yes: project `bugcrowdninja-b0e3` already holds two Valkey services | P1 $16,500-23,100, P2 $5,280-13,200, P3 $1,650-4,620; 176 rewarded; average payout $4,311.78 | The Valkey migration host-filter finding, built 2026-12-05 | his decision of 2026-12-07 holds the filing; plus the authenticator code | `bugcrowd.com/engagements/aiven-mbb-og` 09:49 EET; `submissions/_SUBMITTED.md` S-004 |
| 6 | Mattermost (`mattermost-mbb-public`) | Bugcrowd | A cloud workspace with teams, channels and files | Yes: `bugcrowd-tawfik-2026.cloud.mattermost.com` with owner, staff and member identities | P1 $2,000, P2 $750, P3 $300, P4 $150; 271 rewarded; average payout $327.96 | Two submissions, both closed: Not applicable, and a duplicate | needs a route the programme has not already answered; plus the authenticator code | `bugcrowd.com/engagements/mattermost-mbb-public` 09:49 EET |
| 7 | Ably | own VDP, email | A free Ably app with its own keys, channels and namespaces | Yes: the vault holds Ably test account A and B | Medium $500 / High $1,000 / Critical $3,000, USD, first disclosure wins | nothing built | none | `ably.com/disclosure` 09:49 EET; `_shared/ACCOUNTS.md` test accounts |
| 8 | Hubstaff | own programme, email | A trial team with its own members and time records | Judgement: a trial team accepts members; not cited | $100 per accepted bug | nothing built | none | `programmes/PROGRAMME-REGISTRY.md` (2026-12-09) |
| 9 | Make | own programme, email | A free organisation with its own scenarios and connections | Unknown: the free plan exists per organisation, user count not stated | no fixed amount, severity-based; **bank transfer only, no PayPal, checking account mandatory, Wise recommended** | nothing built | payout rail for Egypt unverified | `programmes/PROGRAMME-REGISTRY.md` (2026-12-09); shortlist failure table |
| 10 | Hookdeck | own programme, email | A free account with its own sources, connections and logs | Judgement: each test account must be enrolled, so accounts are separate | P1 $1,500 / P2 $1,000 / P3 $500 | nothing built | none | `programmes/PROGRAMME-REGISTRY.md` (2026-12-09) |

## Not ranked, on their face, with the reason in the row

| programme | the gate it fails | what was read |
| --- | --- | --- |
| Swisscom | gate 2 and gate 3 | `vulnerabilities/README.md`, May 2026, "Localsearch Tenant Boundary": issues confined to one tenant are not eligible, an invited user counts as trusted inside that tenant, and only cross-tenant access pays. Localclubs hands a new signup no organisation at all. Measured today with controls: MyLOCALINA returns 403 on every foreign id |
| Bitwarden | gate 1 and gate 3 | HackerOne (blocked), and all 53 in-scope assets carry Bounty "Ineligible" (`hackerone.com/bitwarden/policy_scopes`, 04:41 EET) |
| Vercel | gate 1 and gate 2 | HackerOne (blocked); Hobby is a single-user plan and team seats start at Pro (`vercel.com/pricing`) |
| Doctolib, OVHcloud | gate 1 | YesWeHack: KYC required before any submission, and each programme charges a submission cost in credits. His account exists but no KYC or credit balance is evidenced |
| Superdrug, Marionnaud, ICI PARIS XL, The Perfume Shop, Capital.com, Intigriti itself | gate 1 | Intigriti sign-in stops at an authenticator code with no TOTP in the vault; live check today landed on the login page |
| WordPress (Wordfence, Patchstack) | his rule 55 | WordPress is not a target. No lane proposes it |
| GitLab | his rule 56 and gate 1 | Duplicate farm, and HackerOne is blocked |
| mcp-use | gate 3 | GitHub Security Advisories, advisory and credit only, no bounty |

## HackerOne programmes, demoted with the date

Every one of these is unfileable until **2027-02-18**. They stay on the record so the next board does not
recommend them again.

| programme | what it would have paid | why it is here |
| --- | --- | --- |
| Shopify | Critical $50,000-200,000, 90-day average $115,180 | was #1 in today's shortlist; HackerOne block |
| GitLab | Critical $20,000-35,000 | was #2 in today's shortlist; HackerOne block and rule 56 |
| Bitwarden | Bounty ineligible on every asset | HackerOne block, and nothing to be paid anyway |
| Vercel | averages $1,198 / $1,500 / $2,842 / $9,500 | HackerOne block |
| TikTok | average $830-1,000, top $5,000-30,000 | HackerOne block |
| Temu | $500-25,000 by band | HackerOne block |
| OKG (OKX) | $50 up to $1,000,000+, average $400-584 | HackerOne block; all four of his closed reports sit here |
| Automattic | USD bands per asset group | HackerOne block, and rule 55 may reach it |
| LiteLLM VDP | P0 $1,500-3,000, P1 $500-1,500 | reports still go through HackerOne, so blocked with it |

## What this board does not know

- **Bugcrowd's own state.** Signal, the new-account submission limit (one report awaiting review at a time,
  6 per 7 days, `docs.bugcrowd.com` read 09:46 EET), and whether his account is currently limited. All of it
  needs the authenticator code and a signed-in dashboard read.
- **Intigriti's MFA.** Whether a reset is possible without losing the account's submission history is his
  call, not a lane's.
- **YesWeHack's KYC and credits.** Whether the account was ever verified, and what balance it holds.
- **Payout rails for Egypt.** Bugcrowd pays by bank transfer or PayPal; Zoho by PayPal in USD or an Amazon
  gift card; Perlego through its finance team; Make by bank transfer only. Which of these actually lands in
  Egypt is unverified, and a bounty that cannot be received is not a bounty.
- **Whether the two Perlego reports can be re-sent by email** without colliding with the HackerOne
  invitations already sitting on the same findings. That is a question for Perlego's security team, and it
  costs one email to ask.
