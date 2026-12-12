# The duplicate check: twenty minutes, not a day

Three of our eleven answered filings were duplicates. All three were on a surface where the prior reports were visible to the programme, and in one case already public. S-017 and S-018 were the same function, `VerifySimpleForBip0322`, filed six minutes apart, and each was a duplicate of a *different* earlier report. S-016 was a different function in the same library, `VerifyMessage`, and a duplicate of a third.

The gate we built searched the web for the bug class. It did not search the programme's own disclosed reports for the function name, which is where all three answers were. This file is the version that would have caught them.

## 1. The rule the estate already has, and what it was missing

`README.md` rule 2: no work starts on a candidate before a documented duplicate check, written before the first request goes out, in `findings/<candidate>/DUPECHECK.md`. A candidate without that file is not a candidate yet.

That rule is sound and it is not the problem. Four duplicate checks exist in the written form today: `gitlab` (closed 2026-12-05), `wordpress-plugins` twice (2026-12-05 and 2026-12-03), `mcp-use` (2026-12-05). What the checks searched is the problem: **the web, not the payer's own history.** A programme's disclosed reports are not on the web in any searchable form, and they are the one place a duplicate is certain to be visible.

## 2. The order, and the twenty minutes

Six sources, in this order, with a time box. The order is not arbitrary: each source is cheaper to read than the one after it and more likely to close the question.

| # | Source | Minutes | Why this position |
| --- | --- | --- | --- |
| 1 | The programme's **disclosed reports and hacktivity** | 5 | It is the only place a prior report on the same function is certain to be visible. Search the function name, the parameter name and the endpoint, not the class |
| 2 | The vendor's **changelog, release notes and fix commit** | 4 | A fix that landed is a disclosure that happened. It also tells you whether the behaviour you found is intended |
| 3 | **CVE / NVD / advisory databases** for the product and its dependencies | 3 | Cheap, and it settles the "known issue" question the reviewer will ask |
| 4 | **Public writeups**, by endpoint and by parameter | 4 | Where a researcher published the shape without a CVE. Search the parameter, not the class |
| 5 | The **vendor's public issue tracker** and the upstream project's own issues | 2 | The fix may be discussed before it is shipped, and the upstream project is where a client-side primitive gets argued |
| 6 | The **upstream project's own CVE set**, for anything the product embeds | 2 | A managed service's bug is often its dependency's bug, and the dependency's CVE list is public even when the service's is not |

Twenty minutes, then write the verdict. A check that runs past twenty minutes stops being a check and becomes a research project; the correct output at twenty minutes is `UNKNOWN-CLOSED` with the sources named.

## 3. What to search, by class

The class decides the search terms. Searching "SSRF" finds the class; searching `migration.host` finds the report.

| Class | First search | Then |
| --- | --- | --- |
| Crypto / signature verification | the **function name** in the target repo, then in the programme's disclosed reports | the library's advisories and CVE set; the upstream repo's issues for that function |
| Broken access control / IDOR | the **endpoint path and the parameter name** | the plugin or product's advisory history; the programme's disclosed reports on the same asset |
| SSRF | the **parameter or config field name** plus the product, not "SSRF" alone | the product's CVE list; the upstream client's issues; the writeup space for that field |
| Payment / business logic | the **order-status field and the state transition** | public reports on the same platform (WooCommerce, Shopify apps) for the same transition |
| WordPress plugin | the **plugin slug** plus CVE, plus the Patchstack and Wordfence advisory pages | the plugin's own changelog; wordpress.org support threads |
| Anything on a managed service | the provider's changelog and its published CVE list | the upstream open-source project the service runs |

## 4. What an empty result does and does not mean

This is the sentence that matters, and the Aiven check writes it better than any general advice could. Use this shape, not a shorter one:

> "It establishes that as of 2026-12-07 these six sources were read and none publishes a match. It does **not** establish that no duplicate exists: the class is well known in its generic form, so a triager has seen the shape before, and the specific field is unremarkable enough that someone could have filed it privately. The sentence the record should carry is 'the check was run against these named sources on this date and found nothing', not 'no duplicate exists'."

Three consequences that follow, and each one changes what the report says:

- **An empty result is not permission to file a generic report.** The same Aiven check adds: "a researcher reporting 'SSRF via migration' generically would be a coin flip. This report must lead with the filter asymmetry and the reproduced status string, not with 'SSRF'." The specificity is what survives; the class is what gets deduplicated.
- **A hit is not automatically a duplicate.** Two reports on the same function can be different findings if the impact differs (a read versus a write, a control bypass versus a crash). The test is whether the earlier report describes the same behaviour with the same consequence.
- **A verdict of `UNKNOWN-CLOSED` is a real verdict.** It says the question was asked, against named sources, on a date. It is not the same as unchecked, and it should not be written as if it were.

## 5. Worked example: Aiven for Valkey, 2026-12-07

`programmes/aiven/findings/valkey-migration-host-filter/DUPECHECK.md`. The question that decides the finding: has anyone already published an SSRF through Aiven's Valkey or Redis migration path, where the migration target is caller-controlled and a link-local or internal address is accepted.

| Source | What was looked for | What came back |
| --- | --- | --- |
| Aiven product changelog (`aiven.io/changelog`, read 2026-12-07) | any entry about migration host validation, or blocking private or link-local targets | none. Nearest entries are a private-DNS feature (26 Nov 2026) and a DataHub upgrade (3 Dec 2026) |
| Aiven's CVE list (`bugbounty.fyi/programs/aiven-managed-bug-bounty`, read 2026-12-07) | a CVE against the console or API migration path, or an SSRF in a managed data service | none matching. Eight CVEs listed; nearest are `aiven-db-migrate` privilege escalation (CVE-2025-55282, CVE-2025-55283), a different product, and a Kafka Connect BigQuery SSRF, a different product and parameter |
| HackerOne Aiven hacktivity (`hackerone.com/aiven_ltd/hacktivity`, read 2026-12-07) | any SSRF | one, #1547877 (Kafka Connect JDBC/HTTP sink RCE with SSRF to Jolokia, 2022). Different product, different parameter |
| Bugcrowd programme disclosures (`bugcrowd.com/engagements/aiven-mbb-og`, read 2026-12-07) | disclosed reports or hacktivity | the engagement page publishes neither |
| Redis and Valkey records (`redis/redis` issue #10999, Valkey CVE set) | a fix or CVE for a caller-controlled migration target reaching an internal address | no fix and no CVE for this shape. Issue #10999 (cross-protocol SSRF mitigation) was closed as "solved since redis 3.2", about Redis's own client-driven `MIGRATE`/`REPLICAOF`, not a provider's config validation. The Valkey CVEs are cluster-bus and slot-migration faults (e.g. CVE-2026-85522), not this |
| Writeup space ("Valkey migration SSRF", "Redis MIGRATE SSRF", "Aiven SSRF migration") | a published writeup | nothing on this shape. What exists is textbook treatment of `MIGRATE` as a client-driven primitive, which needs an authenticated Redis user |

**Verdict: `UNKNOWN-CLOSED`**, unchanged from the first pass, now with the sources named and the date attached so a later reader can re-run it rather than re-argue it. What the check buys is not certainty. It is that the report leads with the filter asymmetry and the reproduced status string, because that is the part nobody has published.

## 6. How to record it so a later reader can tell a run check from an unchecked row

The file is `findings/<candidate>/DUPECHECK.md` and it carries, in this order:

1. **The finding under test, in one paragraph**, with the exact asset and the exact field. A check against a vague statement is not a check.
2. **The source table**: source, what was looked for, result, and the date read. A source with no date is an unchecked row wearing a check's clothes.
3. **The verdict**, from three values only: `DUPLICATE` (with the prior report id), `NOT-A-DUPLICATE` (with what the earlier report covers that this one does not), `UNKNOWN-CLOSED` (with the reason it could not be closed).
4. **The sentence about what the check does not establish**, in the shape of section 4.
5. **The residual duplicate risk, and what the report must lead with** because of it.

Estate-wide, the distinction the reader needs is between a row that was checked and a row that was not. `STATE.md` already carries both states in the same table: five candidates with a written check and its date, and ten rows reading "no candidate, no gate, no duplicate check". That phrase is honest and it is the one to keep. The failure mode is not a wrong verdict; it is a row that looks checked because nobody wrote "unchecked".

## 7. What this cannot tell you

- **No public source covers a programme's private reports.** The check can only see what the programme discloses. A duplicate of an undisclosed report is unknowable from outside, which is why the verdict is `UNKNOWN-CLOSED` and not `NOT-A-DUPLICATE`.
- **HackerOne and Bugcrowd do not expose the same surfaces.** Bugcrowd's Aiven engagement publishes neither disclosed reports nor hacktivity; HackerOne's Aiven hacktivity is readable. A programme with no disclosure page cannot be checked at source 1 at all, and the file must say so rather than implying the source was empty.
- **The twenty minutes is a budget, not a measurement.** No check in the estate records its own duration, so we cannot say what the four written checks actually cost.
- **Three of our duplicates were preventable and the fourth was not tested.** We know what the gate missed; we do not know how many of the eight sent reports without a verdict would also have been duplicates.
