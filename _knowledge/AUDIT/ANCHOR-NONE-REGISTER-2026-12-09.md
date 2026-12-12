# Anchors that do not resolve: the `[A: none]` register (2026-12-09)

Base: `origin/main` at `63589f78`. Command: `python3 scripts/knowledge-lint.py --repo . --report`.

## What the 49 were

At that base the lint read **199 rows, 243 anchors, 194 resolving, 0 failures**. The 49 anchors that did not
resolve were not broken anchors. Every one of them was `[A: none]`, which is the instrument
`AUDIT/QUALITY-AUDIT.md` section 6.1 defines for a row whose source publishes no request:

- No anchor failed L2 (key missing from `sources/SOURCES.md`), L3 (capture path differs from the key's Local copy, or
  the file is missing) or L4 (fragment not verbatim in its capture). The count of anchors that name a target and fail
  to reach it is **0**.
- 49 of the 49 were `[A: none]`, each on a row whose Shape cell says in its own words that the source holds no request
  and whose Provenance is `P`, which is exactly what L1 requires of that anchor.
- **None of them is in `_knowledge/classes/knowledge/*.md`.** That tree holds 47 rows and 59 anchors, and all 59
  resolve. The 49 sit in the stack `PRIMITIVES.md` files: `classes` 8, `hybris-platform` 11, `mattermost` 9,
  `hybris-occ` 7, `wordpress` 6, `clinical` (four vendors) 8.

So there was no path to correct and no line range to re-point: an anchor in this library is a key, a verbatim
fragment and a capture path, and the anchors that fail to reach their target number zero.

## Resolved in this pass

| Row | What changed | Why |
| --- | --- | --- |
| `classes/PRIMITIVES.md:116` `C15` | `[A: none]` replaced by three anchors on `X19`, and Provenance `P` to `F` | The row said "No request line is in the capture". Its capture, `captures/x19-smuggling-front-door.md`, holds the malformed `POST` at line 106, the absolute URL smuggled in its body at line 117 and the `Location: https://d3d-ejdwaudvfxgqfkbq.z01.azurefd.net/` the edge built from it at line 200. The row names a request a lane can send, quoted from a source a reader can open, which is the legend's definition of `F`, so the provenance moved with the anchor. `AUDIT/QUALITY-AUDIT.md` section 2a records the change against its 2026-12-08 reading. |

## Recorded as unresolvable, with the reason

Forty-eight rows keep `[A: none]`. Each one is a row whose artefact is a reading order, a method or an absence, so
there is no request to quote; the "What was checked" column is the machine check run on every capture the row cites,
counting lines that begin with an HTTP method and a path, and fenced code blocks.

| Row | Id | Kind | Why it cannot resolve | What was checked |
| --- | --- | --- | --- | --- |
| `classes/PRIMITIVES.md:107` | C6 | published source holds no request | X10 is the vendor's own demo page for GitLab EE 17.8.4. It describes the signed-assertion chain and prints no request line, so the row is a reading order over a described mechanism. | X10: 0 request lines, 0 code blocks |
| `classes/PRIMITIVES.md:117` | C16 | published source holds no request | X8 describes a browser extension driving an agent in five browsers. The artefact is the extension and the page it feeds the agent, not an HTTP request, so there is no request line to quote. | X8: 0 request lines, 0 code blocks |
| `classes/PRIMITIVES.md:121` | C20 | published source holds no request | X21 describes a policy-reading procedure over a published gadget dataset. The row's artefact is the matching procedure, not a request. | X21: 0 request lines, 0 code blocks |
| `classes/PRIMITIVES.md:141` | C32 | published source holds no request | X31 describes three implementations in prose, parameter to cookie, parameter to a client-initiated request, and code reuse. It prints no request line for any of them. | X31: 0 request lines, 0 code blocks |
| `classes/PRIMITIVES.md:144` | C41 | no external source | The Source cell is `-`. The row is our own chain with no capture behind it, so there is nothing to quote. | Source is `-`: no capture |
| `classes/PRIMITIVES.md:178` | C37 | published source holds no request | X36 describes a certificate read and a namespace walk. The capture holds no request line. | X36: 0 request lines, 0 code blocks |
| `classes/PRIMITIVES.md:181` | C40 | reading order, artefact in the capture is a payload | The row's claim is a method, fuzz the message shape then trace the executor, which the legend puts at P, so no request is its artefact. The capture does hold the counterexample message shape at lines 82-85, `ReserveAssetDeposited(50_000)` and `DepositAsset { to: me }`. If the row is ever re-graded F, that is the payload its anchor would quote; until then the anchor would be a payload on a reading-order row. | X38: 0 request lines, 6 code blocks |
| `clinical/healthera/PRIMITIVES.md:19` | 65 | vendor page holds no request | S76 and S77 are the vendor's public pages. They name the capability and print no request shape. | S76: 0 request lines, 0 code blocks; S77: 0 request lines, 0 code blocks |
| `clinical/healthera/PRIMITIVES.md:20` | 66 | vendor page holds no request | S76 describes the partner handoff in prose and prints no request. | S76: 0 request lines, 0 code blocks |
| `clinical/healthera/PRIMITIVES.md:21` | 67 | vendor page holds no request | S77 describes the pharmacy and patient flow and prints no request. | S77: 0 request lines, 0 code blocks |
| `clinical/healthhero/PRIMITIVES.md:23` | 68 | our own read, no request | S81 is our own read of the member-facing page. It records a sequence, reset then register, and no request. | S81: 0 request lines, 0 code blocks |
| `clinical/healthhero/PRIMITIVES.md:24` | 69 | our own read, no request | S83 is our capture of a client-rendered shell. The code check happens after it loads and no request is in the capture. | S83: 0 request lines, 0 code blocks |
| `clinical/healthhero/PRIMITIVES.md:25` | 70 | vendor page holds no request | S80 is the vendor's page. It prints no request. | S80: 0 request lines, 0 code blocks |
| `clinical/meddbase/PRIMITIVES.md:33` | 61 | the claim is an absence | The row's claim is an absence: the published API documents no sign-out-everywhere and no invalidation on a password reset. S64 and S66 document the routes the API does have, login, logout and validate, and none of them is the request the row is about, so there is nothing to quote for the thing that is not there. | S64: 0 request lines, 0 code blocks; S66: 0 request lines, 12 code blocks |
| `clinical/zava/PRIMITIVES.md:22` | 64 | vendor page holds no request | S70 is the vendor's page. It prints no request. | S70: 0 request lines, 0 code blocks |
| `hybris-occ/PRIMITIVES.md:34` | 13 | advisory names the class only | S12 is the CVE record. It names the class of endpoint and prints no request line. | S12: 0 request lines, 0 code blocks |
| `hybris-occ/PRIMITIVES.md:35` | 14 | advisory names the class only | S7 is the vendor note. It names the fields exposed and prints no request line. | S7: 0 request lines, 0 code blocks |
| `hybris-occ/PRIMITIVES.md:36` | 15 | advisory names the class only | S8 is the vendor note. It names the exposed URL parameters and prints no request line. | S8: 0 request lines, 0 code blocks |
| `hybris-occ/PRIMITIVES.md:39` | 31 | the claim is an absence | S1 is the CartsController reference. It lists the cart routes and holds no points-bearing route, which is the row's claim, so there is no request to quote for the route that is not there. | S1: 0 request lines, 0 code blocks |
| `hybris-occ/PRIMITIVES.md:40` | 32 | advisory names the class only | S40 states the assumption, points credited at a status that does not imply payment, and prints no request. | S40: 0 request lines, 0 code blocks |
| `hybris-occ/PRIMITIVES.md:50` | 40 | no external source | The Source cell is `-`. Our own lane's method, with no capture to quote. | Source is `-`: no capture |
| `hybris-occ/PRIMITIVES.md:51` | 41 | no external source | The Source cell is `-`. Two endpoint names recorded from our own reading, with no capture to quote. | Source is `-`: no capture |
| `hybris-platform/PRIMITIVES.md:20` | 23 | no external source | The Source cell is `-`. Our own measurement, with no capture to quote. | Source is `-`: no capture |
| `hybris-platform/PRIMITIVES.md:22` | 25 | no external source | The Source cell is `-`. Our own note that no capture holds the token request. | Source is `-`: no capture |
| `hybris-platform/PRIMITIVES.md:28` | 9 | advisory names the class only | S10 and S11 are the advisory and the vendor note. They name the class and the release and print no request. | S10: 0 request lines, 0 code blocks; S11: 0 request lines, 2 code blocks |
| `hybris-platform/PRIMITIVES.md:30` | 12 | advisory names the class only | S16 is the advisory. It names the vulnerable functions and prints no request. | S16: 0 request lines, 0 code blocks |
| `hybris-platform/PRIMITIVES.md:31` | 18 | the capture beside the row is about another route | S33 is the Beanshell capture. It covers the form-validation route and holds nothing about the administration console, which is the row's subject. | S33: 0 request lines, 0 code blocks |
| `hybris-platform/PRIMITIVES.md:32` | 19 | advisory names the class only | S28 is the advisory. It names the component and prints no request. | S28: 0 request lines, 0 code blocks |
| `hybris-platform/PRIMITIVES.md:39` | 16 | advisory names the class only | S24 and S25 are the advisory and the FAQ. They describe the sequence and print no request. | S24: 0 request lines, 0 code blocks; S25: 0 request lines, 0 code blocks |
| `hybris-platform/PRIMITIVES.md:40` | 17 | advisory names the class only | S26 and S27 are the note and the FAQ. They name the class and print no request. | S26: 0 request lines, 0 code blocks; S27: 0 request lines, 0 code blocks |
| `hybris-platform/PRIMITIVES.md:41` | 28 | advisory names the class only | S23 is the advisory. It names the cookie attribute and prints no request. | S23: 0 request lines, 0 code blocks |
| `hybris-platform/PRIMITIVES.md:47` | 37 | no external source | The Source cell is `-`. The XML body is recorded from our own reading and no capture holds the request. | Source is `-`: no capture |
| `hybris-platform/PRIMITIVES.md:48` | 42 | advisory names the class only | S21 is the advisory. It names the component and the race and prints no request. | S21: 0 request lines, 0 code blocks |
| `mattermost/PRIMITIVES.md:32` | 73 | reference documentation holds no request | S86 is the advanced-permissions documentation. It describes the system scheme and the team override and prints no request. | S86: 0 request lines, 0 code blocks |
| `mattermost/PRIMITIVES.md:33` | 74 | reference documentation holds no request | S87 is the plugin access-control documentation. It names the route family and prints no request. | S87: 0 request lines, 0 code blocks |
| `mattermost/PRIMITIVES.md:34` | 75 | reference documentation holds no request | S87 names the route family and prints no request. | S87: 0 request lines, 0 code blocks |
| `mattermost/PRIMITIVES.md:36` | 77 | reference documentation holds no request | S92 is the plugin SDK reference. It names the permission helpers and prints no request. | S92: 0 request lines, 0 code blocks |
| `mattermost/PRIMITIVES.md:45` | 81 | language reference, code is not a request | S93 is the Go `database/sql` reference. Its code blocks are Go calls, not requests. | S93: 0 request lines, 8 code blocks |
| `mattermost/PRIMITIVES.md:46` | 82 | language reference, code is not a request | S94 is the Go `path/filepath` reference. Its code blocks are Go calls, not requests. | S94: 0 request lines, 54 code blocks |
| `mattermost/PRIMITIVES.md:47` | 83 | language reference, code is not a request | S95 is the Go `html/template` reference. Its code blocks are Go calls, not requests. | S95: 0 request lines, 59 code blocks |
| `mattermost/PRIMITIVES.md:48` | 84 | language reference, code is not a request | S96 is the Go `math/rand` reference. Its code blocks are Go calls, not requests. | S96: 0 request lines, 52 code blocks |
| `mattermost/PRIMITIVES.md:54` | 85 | reference documentation holds no request | S89 and S92 are the documentation and the SDK reference. They name the helpers and print no request. | S89: 0 request lines, 0 code blocks; S92: 0 request lines, 0 code blocks |
| `wordpress/PRIMITIVES.md:33` | 46 | reference documentation holds no request | S44, S46 and S55 are the WordPress handbooks. Their code registers routes and checks capabilities, and no capture holds a request to the handler. | S44: 0 request lines, 8 code blocks; S46: 0 request lines, 48 code blocks; S55: 0 request lines, 8 code blocks |
| `wordpress/PRIMITIVES.md:35` | 48 | reference documentation holds no request | S51 and S58 are the options handbook and `register_setting`. Their code writes an option, and no capture holds a request. | S51: 0 request lines, 4 code blocks; S58: 0 request lines, 12 code blocks |
| `wordpress/PRIMITIVES.md:36` | 53 | language reference, code is not a request | S53 is the PHP type-juggling reference. Its code blocks are comparisons, not requests. | S53: 0 request lines, 20 code blocks |
| `wordpress/PRIMITIVES.md:42` | 49 | language reference, code is not a request | S48 is the `wpdb::prepare` reference. Its code blocks are PHP calls, not requests. | S48: 0 request lines, 14 code blocks |
| `wordpress/PRIMITIVES.md:44` | 51 | language reference, code is not a request | S49 and S56 are the `unserialize` reference and `maybe_unserialize`. Their code blocks are PHP calls, not requests. | S49: 0 request lines, 52 code blocks; S56: 0 request lines, 4 code blocks |
| `wordpress/PRIMITIVES.md:46` | 54 | reference documentation holds no request | S52 and S59 are the sanitizing-data handbook and the shortcode reference. No capture holds the request that stores the attribute. | S52: 0 request lines, 8 code blocks; S59: 0 request lines, 0 code blocks |

## Counts

- Unresolved at `63589f78`: **49**. Resolved here: **1** (`C15`). Recorded with a reason: **48**.
- After this patch the same command reads **199 rows, 245 anchors, 197 resolving, 0 failures**, and the lint's new
  reconciliation line reads `197 resolve verbatim, 48 are [A: none] (no target by design), 0 fail L2/L3/L4`.
  `197 + 48 = 245`, which is the anchor count, so nothing is unaccounted for.

## How this register stays honest

- It is keyed by row id and file, not by a count, so rows added by another patch do not silently leave it stale: the
  lint's reconciliation line prints the live `[A: none]` total, and a number above 48 means a row here is missing.
- A row leaves this table only by gaining an anchor whose fragment is in its own capture, as `C15` did. Nothing here is
  promoted by re-reading prose.
- The two rows the section 2a read of 2026-12-08 named as needing their cell to say so (`C13`, `C17`) are not in this
  table. They carry an anchor and a shape that reads as a request, which is a different defect from a row that records
  an absence, and they are not `[A: none]` rows.
