# Cloudinary C1 - what it pays, and what it cost to produce

Written 2026-12-11 21:13 EET. One finding, priced against the programme's own published figures and against what the
tree shows it took to produce. Every number below names the file and line it was read from, or the command that
counted it.

## The finding

`programmes/cloudinary/findings/C1-REPORT-FILING.md` is the filing text for the Claimable Cloud handoff token: the claim
page sends the token to eleven third-party hosts, and claiming does not revoke the credentials. Its asset is
`POST https://api.cloudinary.com/v1_1/provisioning/clouds`, listed in the programme's own targets. **The filing argues
P4** (its section 7 carries the rating argument); it is written and not filed.

## What it pays

Cloudinary's programme page, as captured in `programmes/cloudinary/READINESS.md:12-14` (read 2026-12-10):

- **Pays:** yes. 217 vulnerabilities rewarded, average payout **$3,750** over the last three months; programme started
  2018-02-14.
- **Bands, as published:** P1 **$7,000** · P2 **$2,000-$4,000** · P3 **$500-$2,000** · P4 **$0-$500**.
- **Platform:** Bugcrowd, `https://bugcrowd.com/engagements/cloudinary` (`READINESS.md:9`).

The filing's own P4 rating falls in the last band, **$0-$500**. The $3,750 average is over rewarded reports only, so it
is the size of a typical win on this programme and not what this finding is expected to pay; the band is the honest
number for it.

## What it cost to produce

Counted in this tree on 2026-12-11, not estimated:

| What | Count | How it was counted |
| --- | --- | --- |
| Finding files | 18 | `ls programmes/cloudinary/findings/*.md \| wc -l` |
| Attempt files | 2 | `ls programmes/cloudinary/attempts/*.md \| wc -l` |
| Programme documents at the root | 22 | `ls programmes/cloudinary/*.md \| wc -l` |
| Days the programme moved | 6 commit dates, 2026-12-05 to 2026-12-10 | `git log --format=%cs -- programmes/cloudinary \| sort -u \| wc -l` |

**Hours are not recorded anywhere in the tree**, so this page does not state one. The count above is files and days,
which is what the record actually holds.

## What moves it, and what it is worth until then

The lane cannot file: the Bugcrowd account does not sign in (`_knowledge/economics/BLOCKED-2026-12-09.md`, blocker 1),
and `programmes/cloudinary/STATE.md:23-25` records that no live account is written down in the repo. Until the filing is
sent, this finding's value is **$0 banked against a $0-$500 band**, and the cost above is already spent.
