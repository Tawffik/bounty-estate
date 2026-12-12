> **Reference, not the record.** The roster is `_shared/AGENTS.json`; this file points at it and does not restate its numbers. A count here that disagrees with the owner is this file being wrong.

# LANES.md - every project, its lanes, and the agents and wakes carrying them

**Entry point.** `AGENTS.md` is the file this one sends you to; `_shared/START-HERE.md` carries the read order.

**Generated, not written, with one part written: the lane rows.** `scripts/lanes.py` builds this file from the estate's own sources: `programmes/_INDEX.md` for the projects, `_shared/AGENT-TASKS.md` for the lane bindings, `_shared/AGENT-ROSTER.md` for who the scheduler holds, and the live task list, todo list and wake list for the state of every row. A row's lane name, project and agent are the registration, and `_knowledge/lanes-registered.json` carries it, so a lane keeps its row even when the file is rebuilt from a base that never saw it; every other cell in the row is read from the estate on each run. Register a lane there, and change anything else here only in the source it was read from, because the next run overwrites it.

**Run it, do not edit it.** `python3 scripts/lanes.py --repo . --live --write` rebuilds this file from the sources named above, and `python3 scripts/lanes.py --repo . --check` exits 0 only when the copy on disk is what those sources produce. No gate and no workflow runs either one: a person runs them when a lane is registered or when a row's state looks wrong, which is why the harness map records this script as run by hand under this document rather than as wired.

**Readings behind this copy.** task list 2026-12-12T00:13:00+00:00; roster 2026-12-11T23:27:03Z; 50 todo(s) read.

Sources: the task list from a snapshot file; the todo list from a snapshot file; the wake list from a snapshot file.

## Where the count is, and the findings

- **The count is not in this file.** How many lanes there are, how many are live and who is on each one is `_shared/LANE-REGISTRY.md`, and it is the only file that answers it. This file is the per-project map: which lane sits under which project, what surface it covers, and what state its own row records. Two files with a total is how the estate came to have two answers.
- Off the board, each with the written reason it has neither an agent nor a wake: Aswatson estate map; Chat memory keeper; Class axis; Harness gate; Method and target pipeline; Okx lane; Shopify candidate lane; Small tasks pool; Stack library; Superdrug OAuth and client family.
- No lane with a live agent and no wake.
- An agent running on a project with no lane in the registry - rule 2, work off the books: none. The 19 agent(s) in the estate group with no lane: STATE push (agent-01M9H45E7NY3V9Q9NTH38BYVWF); His 22 items, next batch (agent-01M9J66QKY3WC5P8J1MR1MXMC0); render the arabic piece for real (agent-01M9K170H28SZMSCMS8C56X323); one screen, all rooms live (agent-01M9K1NDRQCJ94E06X029AN8SA); agents room: every agent live (agent-01M9K2F5P96QABCH219VQ41NPJ); data science submission: finish and verify (agent-01M9K3ST5MK62HQRCFVPDR16FP); register free AI providers with his email (agent-01M9KD8558W15AVPJCHR1XPNWG); bug bounty final plan (agent-01M9KDZDWJZJ3ENJJ08A4ZHK55); free model hosting research (agent-01M9KEF9HBMD192TMCR97E230N); index all 82 repos on the host (agent-01M9KEK2ZNQ5DX89MXD0GM7HWX); first real hunt run on Zoho across all rooms (agent-01M9KES8DW34WRHF8FR42NMM61); work distribution: every open item to a lane (agent-01M9KF8E9FCQJE1QKBJN9VSYC2); hunter environment: browser, proxy, mailboxes, two identiti… (agent-01M9KG0YT54PGPKW9V8A46KSXY); joint design session: lanes, agents and models on the whole… (agent-01M9KG3RFABQDM0V5NDHCPF8P7); joint session rerun: positions on the text, not the path (agent-01M9KGPSNQ52CZPPBHZ3WM393R); data science presentation: pro video and a phone-runnable l… (agent-01M9KGV914CF9S7W24QXEVH4A9); zero-cost hunter runtime: Actions + free mail routing (agent-01M9KGW00AZJBZ4V31JKCXV81N); free options catalogue: models, hosts, mail, proxy, browser… (agent-01M9KGZTE6T53HAQ44QRAAV48Q); evaluate ARTEX repo and packet.ai free DeepSeek (agent-01M9KH7M5A76E1B0SFYEBNCC9X).

## One line per project

| project | programme | lanes | running | idle | finished | no agent | no wake | unregistered |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| programmes/eternal/NEXT-MOVE.md | not named in the index | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| superdrug | Intigriti | 16 | 0 | 0 | 16 | 0 | 0 | 0 |
| aswatson | Superdrug/Savers estate | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| aiven | Bugcrowd | 1 | 0 | 0 | 1 | 0 | 0 | 0 |
| wordpress-plugins | Wordfence | 1 | 0 | 0 | 1 | 0 | 0 | 0 |
| gitlab | HackerOne | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| mcp-use | GHSA | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| vercel | HackerOne | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| cloudinary | not named in the index | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| mattermost | Bugcrowd | 1 | 0 | 0 | 1 | 0 | 0 | 0 |
| shopify | HackerOne | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| automattic | HackerOne | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| litellm | HackerOne VDP, embedded form | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| make-com | self-run | 1 | 0 | 0 | 1 | 0 | 0 | 0 |
| ably | not named in the index | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| doctolib | not named in the index | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| okx | HackerOne/okg | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| capital | not named in the index | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| rowi | not named in the index | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| ssv | Immunefi | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| temu | not named in the index | 1 | 0 | 0 | 1 | 0 | 0 | 0 |
| tiktok | not named in the index | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| volkis | not named in the index | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| ankr | not named in the index | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| apify-mcp-server | GHSA | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| open-webui | GHSA | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| hookdeck | its own programme, by email | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| hubstaff | email route | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| perlego | email route | 2 | 0 | 1 | 1 | 0 | 0 | 0 |
| swisscom | self-hosted, by email | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| reddit | HackerOne | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| soundcloud | Bugcrowd | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| temu-2fa | not named in the index | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| theperfumeshop | not named in the index | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| iciparisxl | not named in the index | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| doit | not named in the index | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| classdojo | first-party VDP, by email | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| lido-lend | Immunefi | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| bitwarden | not named in the index | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| google-vrp | not named in the index | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| marionnaud | not named in the index | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| ovhcloud | not named in the index | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| vinted | not named in the index | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| estate | none (estate work) | 32 | 4 | 3 | 25 | 0 | 0 | 19 |

## The lanes, one row per lane, grouped under its project

| project | programme | lane | surface (host or host family) | agent | todo | wake | state | last recorded cell and result |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| programmes/eternal/NEXT-MOVE.md | not named in the index | (no lane) | unknown (no scope or ledger hosts) | none | none | none | no lane | unknown: None; index: live; nothing |
| superdrug | Intigriti | Clinics and booking | *.superdrug.com, *.superdrugmobile.com, *.savers.co.uk | agent-01M9EMMYE725V5EH7QKKX3QJ4K | none | none | finished (its agent is not in the live task list) | api-superdrug-com / logic: tested_negative, 78/390 cells terminal (20.0%); the programme's cell, nothing recorded for these hosts |
| superdrug | Intigriti | Closer: one finished report | any in-scope host: the whole programme (no host of its own) | agent-01M9EMNNNGFBG4SQ497RRXZ1Z8 | none | none | finished (its agent is not in the live task list) | api-superdrug-com / logic: tested_negative, 78/390 cells terminal (20.0%); the programme's cell, this lane has no host |
| superdrug | Intigriti | Content and search | *.superdrug.com, *.superdrugmobile.com, *.savers.co.uk | agent-01M9EMN0ATPXNWF5V3K29RDT1D | none | none | finished (its agent is not in the live task list) | api-superdrug-com / logic: tested_negative, 78/390 cells terminal (20.0%); the programme's cell, nothing recorded for these hosts |
| superdrug | Intigriti | header-asserting transport | *.superdrug.com, *.superdrugmobile.com, *.savers.co.uk | agent-01M9EQJEK3TBPGGB6XAJG3TW2M | none | none | finished (its agent is not in the live task list) | api-superdrug-com / logic: tested_negative, 78/390 cells terminal (20.0%); the programme's cell, nothing recorded for these hosts |
| superdrug | Intigriti | Money paths | *.superdrug.com, *.superdrugmobile.com, *.savers.co.uk | agent-01M9EMMZCTQFVQWVPDV382D9Z5 | none | none | finished (its agent is not in the live task list) | api-superdrug-com / logic: tested_negative, 78/390 cells terminal (20.0%); the programme's cell, nothing recorded for these hosts |
| superdrug | Intigriti | object sweep 130 | api.superdrug.com | agent-01M9ESZHJYTYYZJNK06YNNYNJZ | none | none | finished (its agent is not in the live task list) | api-superdrug-com / logic: tested_negative |
| superdrug | Intigriti | Savers API | *.superdrug.com, *.superdrugmobile.com, *.savers.co.uk | agent-01M9EMMT1J6DC8DZQPDERGYP7Q | none | none | finished (its agent is not in the live task list) | api-superdrug-com / logic: tested_negative, 78/390 cells terminal (20.0%); the programme's cell, nothing recorded for these hosts |
| superdrug | Intigriti | Savers app | *.superdrug.com, *.superdrugmobile.com, *.savers.co.uk | agent-01M9EMMW8RR6DZJ8HHMHDZGZND | none | none | finished (its agent is not in the live task list) | api-superdrug-com / logic: tested_negative, 78/390 cells terminal (20.0%); the programme's cell, nothing recorded for these hosts |
| superdrug | Intigriti | Superdrug and Savers storefronts | *.superdrug.com, *.superdrugmobile.com, *.savers.co.uk | agent-01M9EMMV2DW29EBPDCW57CZZJ2 | none | none | finished (its agent is not in the live task list) | api-superdrug-com / logic: tested_negative, 78/390 cells terminal (20.0%); the programme's cell, nothing recorded for these hosts |
| superdrug | Intigriti | Superdrug API authz | *.superdrug.com, *.superdrugmobile.com, *.savers.co.uk | agent-01M9EMAZS7WV158F8X0X8QNEC7 | none | none | finished (its agent is not in the live task list) | api-superdrug-com / logic: tested_negative, 78/390 cells terminal (20.0%); the programme's cell, nothing recorded for these hosts |
| superdrug | Intigriti | Superdrug app session | *.superdrug.com, *.superdrugmobile.com, *.savers.co.uk | agent-01M9EMB35K316SAGCM9PN2TDNZ | none | none | finished (its agent is not in the live task list) | api-superdrug-com / logic: tested_negative, 78/390 cells terminal (20.0%); the programme's cell, nothing recorded for these hosts |
| superdrug | Intigriti | Superdrug evidence pack | *.superdrug.com, *.superdrugmobile.com, *.savers.co.uk | agent-01M982BSJRQMAR2H3SG253PP2R | none | none | finished (its agent is not in the live task list; its task row records its last run 2026-12-10 04:39) | api-superdrug-com / logic: tested_negative, 78/390 cells terminal (20.0%); the programme's cell, nothing recorded for these hosts |
| superdrug | Intigriti | Superdrug fixture lane | *.superdrug.com, *.superdrugmobile.com, *.savers.co.uk | agent-01M9F917SXCM179BDPAPVFTND7 | none | none | finished (its agent is not in the live task list; its task row records its last run 2026-12-10 02:07) | api-superdrug-com / logic: tested_negative, 78/390 cells terminal (20.0%); the programme's cell, nothing recorded for these hosts |
| superdrug | Intigriti | Superdrug health hosts | *.superdrug.com, *.superdrugmobile.com, *.savers.co.uk | agent-01M9EMB6896EEZJ8353VDT2B0W | none | none | finished (its agent is not in the live task list) | api-superdrug-com / logic: tested_negative, 78/390 cells terminal (20.0%); the programme's cell, nothing recorded for these hosts |
| superdrug | Intigriti | Superdrug target lock | *.superdrug.com, *.superdrugmobile.com, *.savers.co.uk | agent-01M9EVEFWF8VFRGYBPS5MRNFSD | none | none | finished (its agent is not in the live task list; its task row records its last run 2026-12-10 17:24) | api-superdrug-com / logic: tested_negative, 78/390 cells terminal (20.0%); the programme's cell, nothing recorded for these hosts |
| superdrug | Intigriti | System map | *.superdrug.com, *.superdrugmobile.com, *.savers.co.uk | agent-01M9EVEFWF8VFRGYBPS5MRNFSD | none | none | finished (its agent is not in the live task list; its task row records its last run 2026-12-10 04:20) | api-superdrug-com / logic: tested_negative, 78/390 cells terminal (20.0%); the programme's cell, nothing recorded for these hosts |
| aswatson | Superdrug/Savers estate | (no lane) | *.superdrug.com, *.savers.co.uk, *.iciparisxl.nl (+17 more) | none | none | none | no lane | unassigned / authn: tested_negative, 0/663 cells terminal (0.0%); index: live; no SCOPE.md of its own - the scope is the brand programmes', and zt_gate warns about it |
| aiven | Bugcrowd | Programme watch lane | *.aiven.io, *.aivencloud.com | agent-01M93WV7Z96BEDXTV7FH3ZVY9A | none | none | finished (its agent is not in the live task list; its task row records its last run 2026-12-11 08:58) | unknown: no LEDGER.json and no STATE.md under programmes/aiven/ |
| wordpress-plugins | Wordfence | WPScan reply watch | unknown (no scope or ledger hosts) | agent-01M97VT478NPK1G9P2KGM768H7 | none | none | finished (its agent is not in the live task list; its task row records its last run 2026-12-09 17:41) | unlimited-elements-stored-xss / xss: tested_negative, 10/377 cells terminal (2.7%); the programme's cell, this lane has no host |
| gitlab | HackerOne | (no lane) | unknown (no scope or ledger hosts) | none | none | none | no lane | cluster-agent-token-resolution / authn: tested_negative, 6/169 cells terminal (3.6%); index: blocked; The candidate's own duplicate check found GitLab's 18.9 access model; whether the behaviour is inte… |
| mcp-use | GHSA | (no lane) | unknown (no scope or ledger hosts) | none | none | none | no lane | unassigned / authz: candidate; index: blocked; Only return is an advisory and a CVE; no money |
| vercel | HackerOne | (no lane) | *.vercel.com, *.v0.dev, *.v0.app (+1 more) | none | none | none | no lane | swr / authz: tested_negative, 8/312 cells terminal (2.6%); index: quiet; Coverage 8 of 247 cells (3.2%), read from LEDGER.json (zt-ledger/1, compiled 2026-12-06T00:05:07Z,… |
| cloudinary | not named in the index | (no lane) | *.cloudinary.com | none | none | none | no lane | no cell recorded: 0/65 cells terminal (0.0%); index: quiet; Coverage unknown, not zero: the scope page was never read, so the grid cannot be enumerated and LED… |
| mattermost | Bugcrowd | Chain runner | *.mattermost.com | agent-01M9B7M82DERYXX22BT7469J88 | none | none | finished (its agent is not in the live task list; its task row records its last run 2026-12-10 02:07) | Guest boundary (api4 + WebSocket) / unclassified: tested_negative, 0/221 cells terminal (0.0%); the programme's cell, nothing recorded for these hosts |
| shopify | HackerOne | (no lane) | *.myshopify.com, *.shop.com, *.shop.app (+4 more) | none | none | none | no lane | shop-minis / unclassified: tested_negative, 1/338 cells terminal (0.3%); index: parked; No signup is needed: five Shopify entries are in the vault and none has been signed into since 2026… |
| automattic | HackerOne | (no lane) | *.tumblr.com, *.wordpress.com, *.umblr.com (+13 more) | none | none | none | no lane | unknown: None; index: quiet; Read §8 of the state file before any request: the conditions decide what is eligible, and WordPress… |
| litellm | HackerOne VDP, embedded form | (no lane) | *.litellm.ai | none | none | none | no lane | per-team-error-handling-in-selection / unclassified: tested_negative, 0/390 cells terminal (0.0%); index: live; No account needed: the VDP form triages on HackerOne without one, read 2026-12-09 |
| make-com | self-run | Make.com authorised test | *.make.com | agent-01M9DT5YR5HSVRDTV014JCT08W | none | none | finished (its agent is not in the live task list) | unassigned / authn: tested_negative; the programme's cell, nothing recorded for these hosts |
| ably | not named in the index | (no lane) | *.ably.com, *.ably.net, *.ably.io (+1 more) | none | none | none | no lane | unknown: None; index: parked; Read the scope page and write scope.md. |
| doctolib | not named in the index | (no lane) | *.siilo.com | none | none | none | no lane | no cell recorded: 0/130 cells terminal (0.0%); index: parked; Read the scope page and write scope.md. |
| okx | HackerOne/okg | (no lane) | *.okx.com, *.oklink.com | none | none | none | no lane | unassigned / unclassified: tested_negative, 0/130 cells terminal (0.0%); index: blocked; Closed NO-GO on 2026-12-07 at 15:45 EET by main, on the lane's own exhaustion verdict (programmes/o… |
| capital | not named in the index | (no lane) | *.capital.com, *.itcapital.io | none | none | none | no lane | capital-com / disclosure: tested_negative, 1/169 cells terminal (0.6%); index: parked; Read the scope page and write scope.md. |
| rowi | not named in the index | (no lane) | *.rowi.com, *.sellplus.ru | none | none | none | no lane | rowi-tbank-ru / unclassified: tested_negative, 0/39 cells terminal (0.0%); index: parked; Read the scope page and write scope.md. |
| ssv | Immunefi | (no lane) | unknown (no scope or ledger hosts) | none | none | none | no lane | no cell recorded: 0/65 cells terminal (0.0%); index: parked; Read the scope page and write scope.md. |
| temu | not named in the index | shopify and temu | *.temu.com, *.einnovation.temu | agent-01M9ET6041JASAHD04SNP4KZFH | none | none | finished (its agent is not in the live task list) | unknown: no LEDGER.json and no STATE.md under programmes/temu/ |
| tiktok | not named in the index | (no lane) | *.zhiliaoapp.musically, *.tiktok.com, *.ugc.trill (+15 more) | none | none | none | no lane | unknown: None; index: parked; Read the scope page and write scope.md. |
| volkis | not named in the index | (no lane) | *.volkis.com.au, *.volk.is | none | none | none | no lane | no cell recorded: 0/39 cells terminal (0.0%); index: parked; Read the scope page and write scope.md. |
| ankr | not named in the index | (no lane) | *.ankr.com | none | none | none | no lane | no cell recorded: 0/130 cells terminal (0.0%); index: parked; Decide whether an audit is a target at all. |
| apify-mcp-server | GHSA | (no lane) | unknown (no scope or ledger hosts) | none | none | none | no lane | unknown: None; index: parked; Read the project's security policy and open an intake note. |
| open-webui | GHSA | (no lane) | unknown (no scope or ledger hosts) | none | none | none | no lane | unknown: None; index: parked; Decide which one gets a lane first. |
| hookdeck | its own programme, by email | (no lane) | *.hookdeck.com | none | none | none | no lane | unknown: None; index: blocked; The signup screen accepts a DPA in his name with no liability cap, no arbitration clause and no gov… |
| hubstaff | email route | (no lane) | *.hubstaff.com, *.hubstafftalent.net | none | none | none | no lane | unknown: None; index: live; Read its policy and write scope.md before any request. Email route only: nothing is sent to the pro… |
| perlego | email route | Perlego filing | *.perlego.com, *.perlego.ai | agent-01M9FHV7FYX1TVTDHF6AXJKGZ3 | none | none | finished (its agent is not in the live task list; its task row records its last run 2026-12-10 04:42) | unassigned / authn: tested_negative, 0/39 cells terminal (0.0%); the programme's cell, nothing recorded for these hosts |
| perlego | email route | Perlego reply watch | *.perlego.com, *.perlego.ai | agent-01M9FEH0JG4BEWDG63HKACCNHE | none | id not in the list, next 2026-12-12 06:41 UTC | idle (wake armed, no open todo) | unassigned / authn: tested_negative, 0/39 cells terminal (0.0%); the programme's cell, nothing recorded for these hosts |
| swisscom | self-hosted, by email | (no lane) | *.ajila.com, *.digital.deals, *.adapt-solutions.ch (+124 more) | none | none | none | no lane | unknown: None; index: blocked; His ID and his bank account. No request, no work and no filing until he gives them. |
| reddit | HackerOne | (no lane) | unknown (no scope or ledger hosts) | none | none | none | no lane | unknown: None; index: quiet; Nothing is running and nothing was closed: both attempts ended on the same line, "cookie surfaces c… |
| soundcloud | Bugcrowd | (no lane) | unknown (no scope or ledger hosts) | none | none | none | no lane | unknown: None; index: quiet; Nothing is running and nothing was closed. No state file exists for this programme |
| temu-2fa | not named in the index | (no lane) | unknown (no scope or ledger hosts) | none | none | none | no lane | unknown: None; index: quiet; Nothing is running and nothing was closed: no step has been measured. No state file exists for this… |
| theperfumeshop | not named in the index | (no lane) | *.theperfumeshop.com | none | none | none | no lane | theperfumeshop-com / unclassified: tested_negative, 0/91 cells terminal (0.0%); index: blocked; Its state file names four open rows and each waits on something on our side of the boundary; no lan… |
| iciparisxl | not named in the index | (no lane) | *.iciparisxl.nl, *.iciparisxl.be, *.iciparisxl.lu (+2 more) | none | none | none | no lane | unknown: None; index: blocked; Its state file: two rows open, both waiting on accounts on the brand; no lane is assigned |
| doit | not named in the index | (no lane) | *.doit.com, *.doit-intl.com | none | none | none | no lane | unknown: None; index: quiet; Nothing is running and nothing was closed: three attempts, no candidate. Its queue file is generate… |
| classdojo | first-party VDP, by email | (no lane) | unknown (no scope or ledger hosts) | none | none | none | no lane | unknown: None; index: quiet; Nothing is running and nothing was closed; api.classdojo.com remains unguessed. No state file exist… |
| lido-lend | Immunefi | (no lane) | unknown (no scope or ledger hosts) | none | none | none | no lane | unknown: None; index: quiet; Nothing is running and nothing was closed. No candidate survived its own falsifier, but the exhaust… |
| bitwarden | not named in the index | (no lane) | *.bitwarden.com, *.x8bit.bitwarden, *.8bit.bitwarden (+3 more) | none | none | none | no lane | unknown: None; index: dead; Closed 2026-12-06: the id-from-the-route class is closed deliberately in their code, and the file s… |
| google-vrp | not named in the index | (no lane) | *.google.com, *.blogger.com, *.deepmind.com (+2 more) | none | none | none | no lane | unassigned / unclassified: tested_negative, 0/78 cells terminal (0.0%); index: parked; Its state file sets tier: parked and calls it a documented dead end, not a verdict on the target |
| marionnaud | not named in the index | (no lane) | *.marionnaud.fr, *.marionnaud.at, *.marionnaud.ch (+9 more) | none | none | none | no lane | unknown: None; index: blocked; Its state file: two rows open, both waiting on accounts; no lane is assigned |
| ovhcloud | not named in the index | (no lane) | *.ovh.com, *.soyoustart.com | none | none | none | no lane | unknown: None; index: quiet; Nothing is running and nothing was closed; the lifecycle file carries one row per class and no atte… |
| vinted | not named in the index | (no lane) | *.vintedgo.com, *.vinted.com, *.vinted.net (+1 more) | none | none | none | no lane | vinted-ios-application-app-store-id6320… / authz: tested_negative, 1/208 cells terminal (0.5%); index: blocked; Its state file says tier: live and, in the same line, that the candidate lane is blocked on an acco… |
| estate | none (estate work) | 24h plan | unknown (the registry names no file it owns) | agent-01M9ET9YV1ST6A1WCN0GE1ZX5M | none | none | finished (its agent is not in the live task list; its task row records its last run 2026-12-10 14:28) | unknown: estate lane: no programme record to read |
| estate | none (estate work) | Agent mail notification manager | _shared/AGENT-MAIL-*.md when the lane starts recording each… | agent-01M869HD23HZ0C65SSFWXK74QP | none | none | idle (platform-owned: the platform holds its schedule, and it has no open todo) | unknown: estate lane: no programme record to read |
| estate | none (estate work) | chime preflight | unknown (the registry names no file it owns) | agent-01M9F1F02BH56ZEF7V0H199J3M | none | none | finished (its agent is not in the live task list) | unknown: estate lane: no programme record to read |
| estate | none (estate work) | Class knowledge | _knowledge/classes/knowledge/ (_knowledge/classes/knowledge… | agent-01M9B5ANBCGF9ZZ6DEKFQGBY9N | none | none | finished (its agent is not in the live task list; its task row records its last run 2026-12-11 08:56) | unknown: estate lane: no programme record to read |
| estate | none (estate work) | code review instrument | unknown (the registry names no file it owns) | agent-01M9EVDYJ3ZXX0WJ59X96VWKDN | none | none | finished (its agent is not in the live task list) | unknown: estate lane: no programme record to read |
| estate | none (estate work) | Commitments upkeep | COMMITMENTS-*.md, FINISH-LINES.md | agent-01M9BPP2E7Q3YZVFNT6S9PZ7DS | todo-01M9BPP22YWPAWZSSZY2YW3EWZ COMMITMENTS file kept current (mainte… | id not in the list, next 2026-12-11 23:38 UTC | running | unknown: estate lane: no programme record to read |
| estate | none (estate work) | content pipeline | unknown (the registry names no file it owns) | agent-01M9ESS54JMQ5ZGDG8JGYYWB7H | none | none | finished (its agent is not in the live task list; its task row records its last run 2026-12-10 10:36) | unknown: estate lane: no programme record to read |
| estate | none (estate work) | Daily attempts lane | programmes/*/attempts/ - one host a day, worked against the… | agent-01M9B7M82DERYXX22BT7469J88 | none | none | finished (its agent is not in the live task list; its task row records its last run 2026-12-11 23:20) | unknown: estate lane: no programme record to read |
| estate | none (estate work) | data science project | unknown (the registry names no file it owns) | agent-01M9ESS600GP0NB0K0VNCQM3MN | none | none | finished (its agent is not in the live task list; its task row records its last run 2026-12-10 12:10) | unknown: estate lane: no programme record to read |
| estate | none (estate work) | Entry files | BOOT.md; _knowledge/CONTRACT.md; the read order in AGENTS.m… | agent-01M982BSJRQMAR2H3SG253PP2R | none | none | finished (its agent is not in the live task list; its task row records its last run 2026-12-10 06:33) | unknown: estate lane: no programme record to read |
| estate | none (estate work) | Estate memory audit | _knowledge/AUDIT/ findings from that audit | agent-01M9DQGPPV3V7X6XNWVERP2JZ2 | none | none | finished (its agent is not in the live task list; its task row records its last run 2026-12-09 22:18) | unknown: estate lane: no programme record to read |
| estate | none (estate work) | From finding to paid | the axis it was given, _knowledge/economics/; if its first… | agent-01M9C882AMWRTDD46KPDH6SQRQ | todo-01M8PY3115YK091BNNVXQNZVSQ ذاكرة الشات: أقراها لو الشات اتصفّر | id not in the list, next 2026-12-12 00:53 UTC (+1) | running | unknown: estate lane: no programme record to read |
| estate | none (estate work) | Front-door defect list | _shared/FRONT-DOOR-DEFECTS-2026-12-09.md (the cold-read wor… | agent-01M982BSJRQMAR2H3SG253PP2R | none | none | finished (its agent is not in the live task list; its files last moved 2026-12-09 10:06) | unknown: estate lane: no programme record to read |
| estate | none (estate work) | His words: chat to files | chat-memory/EVERYTHING_HE_ASKED.md in Tawffik/agent-referen… | agent-01M9C882AMWRTDD46KPDH6SQRQ | todo-01M8PY3115YK091BNNVXQNZVSQ ذاكرة الشات: أقراها لو الشات اتصفّر | id not in the list, next 2026-12-12 00:53 UTC (+1) | running | unknown: estate lane: no programme record to read |
| estate | none (estate work) | Immunefi lane scan | unknown (the registry names no file it owns) | agent-01M9F048TM5V4H3Q72XJMB901J | none | none | finished (its agent is not in the live task list) | unknown: estate lane: no programme record to read |
| estate | none (estate work) | Instinct-to-Instinct | _shared/I2I-*.md when the lane starts recording each accept… | agent-01M869HD9DE5PSRG01R2WB14SJ | none | none | idle (platform-owned: the platform holds its schedule, and it has no open todo) | unknown: estate lane: no programme record to read |
| estate | none (estate work) | Knowledge quality audit | _knowledge/AUDIT/, claimed 2026-12-07: QUALITY-AUDIT.md, PA… | agent-01M9B5ANBCGF9ZZ6DEKFQGBY9N | none | none | finished (its agent is not in the live task list; its task row records its last run 2026-12-10 05:43) | unknown: estate lane: no programme record to read |
| estate | none (estate work) | Lifecycle and push | AGENTS.md (the entry point; content changes arrive as main'… | agent-01M982BSJRQMAR2H3SG253PP2R | none | none | finished (its agent is not in the live task list; its task row records its last run 2026-12-10 05:43) | unknown: estate lane: no programme record to read |
| estate | none (estate work) | Mailbox reply sweep | the morning's sweep record, _shared/MAILBOX-SWEEP-*.md | agent-01M9C80830F17WVEFNVEHK2E5K | none | none | finished (its agent is not in the live task list; its task row records its last run 2026-12-09 17:41) | unknown: estate lane: no programme record to read |
| estate | none (estate work) | methodology generator | unknown (the registry names no file it owns) | agent-01M9ET0JW79XNPQMKADNE84WD7 | none | none | finished (its agent is not in the live task list) | unknown: estate lane: no programme record to read |
| estate | none (estate work) | Next-action state file | _shared/NEXT.md header and rules (claimed 2026-12-08 by the… | agent-01M982BSJRQMAR2H3SG253PP2R | none | none | finished (its agent is not in the live task list; its files last moved 2026-12-10 07:15) | unknown: estate lane: no programme record to read |
| estate | none (estate work) | Owner directives | _shared/OWNER-DIRECTIVES.md (claimed 2026-12-07: the dated… | agent-01M80KM63GD47E9MXKG17X0HB3 | none | none | running (reachable on every channel, so it needs no wake) | unknown: estate lane: no programme record to read |
| estate | none (estate work) | Proactive value creation | _shared/PROACTIVE-*.md when the lane starts recording each… | agent-01M869HCGFD8CDN8ZFG0TVRXVV | none | id not in the list, next 2026-12-12 00:38 UTC | idle (platform-owned: the platform holds its schedule, and it has no open todo) | unknown: estate lane: no programme record to read |
| estate | none (estate work) | Radar board | radar/BOARD.md, radar/board.json, radar/pool.csv, radar/rad… | agent-01M93WV7Z96BEDXTV7FH3ZVY9A | none | none | finished (its agent is not in the live task list; its task row records its last run 2026-12-11 22:37) | unknown: estate lane: no programme record to read |
| estate | none (estate work) | read four Zoho report bodies | unknown (the registry names no file it owns) | agent-01M9EWW46A71A8YY6Z0PCFX0KX | none | none | finished (its agent is not in the live task list) | unknown: estate lane: no programme record to read |
| estate | none (estate work) | recon instrument | unknown (the registry names no file it owns) | agent-01M9EVEFWF8VFRGYBPS5MRNFSD | none | none | finished (its agent is not in the live task list; its task row records its last run 2026-12-10 04:22) | unknown: estate lane: no programme record to read |
| estate | none (estate work) | Recon owner: complete map per target | unknown (the registry names no file it owns) | agent-01M9FBJ1XW157FG5TMXJK9MK8P | none | none | finished (its agent is not in the live task list; its task row records its last run 2026-12-10 10:49) | unknown: estate lane: no programme record to read |
| estate | none (estate work) | Scenario corpus | _knowledge/scenarios/ (SCENARIOS.md, CVES.md, README.md, ID… | agent-01M9B5ANBCGF9ZZ6DEKFQGBY9N | none | none | finished (its agent is not in the live task list; its task row records its last run 2026-12-07 18:39) | unknown: estate lane: no programme record to read |
| estate | none (estate work) | schema fuzzing instrument | unknown (the registry names no file it owns) | agent-01M9EV8MWW7GJ5BZRBRV2B99XA | none | none | finished (its agent is not in the live task list) | unknown: estate lane: no programme record to read |
| estate | none (estate work) | skills wave 2 | unknown (the registry names no file it owns) | agent-01M9EPE6M71R7RQF0CNCK04MD7 | none | none | finished (its agent is not in the live task list) | unknown: estate lane: no programme record to read |
| estate | none (estate work) | Submissions ledger | submissions/ | agent-01M9CPE37K4ZQNR7R6VY8ASGDJ | none | none | finished (its agent is not in the live task list; its task row records its last run 2026-12-11 12:34) | unknown: estate lane: no programme record to read |
| estate | none (estate work) | Working standard | WORKING-STANDARD.md (the rules a report is judged against) | agent-01M982BSJRQMAR2H3SG253PP2R | none | none | finished (its agent is not in the live task list) | unknown: estate lane: no programme record to read |

## Unregistered work - an agent running with no lane in the registry

| project | agent | name | what it is doing | wake | todo |
| --- | --- | --- | --- | --- | --- |
| estate | agent-01M9H45E7NY3V9Q9NTH38BYVWF | STATE push | You are a one-shot writer for a single file in the owner's own private repository. You do not decide what goes in it an… | id not in the list, next 2026-12-11 23:30 UTC | todo-01M9H314HXZ60KA1YADWAEPW2F الحالة الحالية (STATE) |
| estate | agent-01M9J66QKY3WC5P8J1MR1MXMC0 | His 22 items, next batch | This list resumes now. It is his own instruction list and it needs nothing from him, which is exactly why it is the rig… | none | todo-01M9E9P24HAR42N29AYYSERWTS الـ٢٢ اللي مش متعملين أو مت… |
| estate | agent-01M9K170H28SZMSCMS8C56X323 | render the arabic piece for real | A claim was made tonight that a video was produced and it was not: the 9:39.1 cut with "qa_gate PASS" has no file behin… | none | todo-01M9FAKBPYR59HK9VH8TAG3H84 قناة الميكانيزم: الفيديو pu… |
| estate | agent-01M9K1NDRQCJ94E06X029AN8SA | one screen, all rooms live | He asked for this twice and it does not exist yet: one screen where every room is visible and live at the same time, no… | none | todo-01M9K2B4PM6AMSZSMCGCZCBJJ0 كل لين على أقوى موديل متاح… |
| estate | agent-01M9K2F5P96QABCH219VQ41NPJ | agents room: every agent live | He wants the agents room to be the room where every agent he actually owns is present and live. His words: add every ag… | none | todo-01M9K2F1ZNTCPVGY0B7N2HQVPT غرفة الايجنتس: كل أيجنت عند… |
| estate | agent-01M9K3ST5MK62HQRCFVPDR16FP | data science submission: finish and verify | He has just given the two things this project was waiting on, and he wants it finished tonight. His message, verbatim i… | none | none |
| estate | agent-01M9KD8558W15AVPJCHR1XPNWG | register free AI providers with his email | He authorised registering accounts on the free AI providers with his email. Do it, within these limits. Email to use: t… | none | none |
| estate | agent-01M9KDZDWJZJ3ENJJ08A4ZHK55 | bug bounty final plan | The planning programme he asked for, and it is the thing everything else serves. Produce one reconciled plan, not anoth… | none | todo-01M9KDZ701SCKMP9RF3TXEWMAP خطة بج باونتي النهائية: رؤي… |
| estate | agent-01M9KEF9HBMD192TMCR97E230N | free model hosting research | He wants to know which providers offer free servers that could host an open-weight model, so a strong uncensored model… | none | none |
| estate | agent-01M9KEK2ZNQ5DX89MXD0GM7HWX | index all 82 repos on the host | He asked whether every GitHub repo of his was downloaded to the server and whether the models started working on them.… | none | none |
| estate | agent-01M9KES8DW34WRHF8FR42NMM61 | first real hunt run on Zoho across all rooms | He wants every room working on a real target so there is measurable output, not claims. Run the first real hunt against… | id not in the list, next 2026-12-11 23:31 UTC | none (its linked todo is closed) |
| estate | agent-01M9KF8E9FCQJE1QKBJN9VSYC2 | work distribution: every open item to a lane | He wants every piece of work and every plan distributed across the rooms, models, server, agents and lanes, and everyth… | none | none |
| estate | agent-01M9KG0YT54PGPKW9V8A46KSXY | hunter environment: browser, proxy, mailboxes, tw… | He wants the estate to run like a security research company with twenty experienced hunters, so the environment has to… | none | none |
| estate | agent-01M9KG3RFABQDM0V5NDHCPF8P7 | joint design session: lanes, agents and models on… | He wants a joint meeting: the lanes, the agents and the models in the rooms, thinking and analysing together, so that e… | none | none |
| estate | agent-01M9KGPSNQ52CZPPBHZ3WM393R | joint session rerun: positions on the text, not t… | The first joint session failed because lanes could not reach the files: eleven of thirteen could not take part and no a… | none | none |
| estate | agent-01M9KGV914CF9S7W24QXEVH4A9 | data science presentation: pro video and a phone-… | He presents the data science project in front of his doctor next week and wants two deliverables that work together. Fi… | none | none |
| estate | agent-01M9KGW00AZJBZ4V31JKCXV81N | zero-cost hunter runtime: Actions + free mail rou… | He has no money to spend, so the answer must be free. Two things to settle and build. First: can the hunter runtime liv… | none | none |
| estate | agent-01M9KGZTE6T53HAQ44QRAAV48Q | free options catalogue: models, hosts, mail, prox… | He wants a wide catalogue of free options, with more choices rather than one, and someone researching it properly. Buil… | none | none |
| estate | agent-01M9KH7M5A76E1B0SFYEBNCC9X | evaluate ARTEX repo and packet.ai free DeepSeek | Two things he sent to evaluate for the work. First, https://github.com/Core-RCE/ARTEX-original-version. The estate alre… | none | none |

## Lanes only one of the two records carries

| lane | in LANES.md | in AGENT-TASKS.md | agent |
| --- | --- | --- | --- |
| Aswatson estate map | yes | no | none |
| Clinics and booking | yes | no | agent-01M9EMMYE725V5EH7QKKX3QJ4K |
| Closer: one finished report | yes | no | agent-01M9EMNNNGFBG4SQ497RRXZ1Z8 |
| Content and search | yes | no | agent-01M9EMN0ATPXNWF5V3K29RDT1D |
| Front-door defect list | yes | no | agent-01M982BSJRQMAR2H3SG253PP2R |
| Immunefi lane scan | yes | no | agent-01M9F048TM5V4H3Q72XJMB901J |
| Make.com authorised test | yes | no | agent-01M9DT5YR5HSVRDTV014JCT08W |
| Money paths | yes | no | agent-01M9EMMZCTQFVQWVPDV382D9Z5 |
| Next-action state file | yes | no | agent-01M982BSJRQMAR2H3SG253PP2R |
| Savers API | yes | no | agent-01M9EMMT1J6DC8DZQPDERGYP7Q |
| Savers app | yes | no | agent-01M9EMMW8RR6DZJ8HHMHDZGZND |
| Superdrug API authz | yes | no | agent-01M9EMAZS7WV158F8X0X8QNEC7 |
| Superdrug OAuth and client family | yes | no | none |
| Superdrug and Savers storefronts | yes | no | agent-01M9EMMV2DW29EBPDCW57CZZJ2 |
| Superdrug app session | yes | no | agent-01M9EMB35K316SAGCM9PN2TDNZ |
| Superdrug health hosts | yes | no | agent-01M9EMB6896EEZJ8353VDT2B0W |
| Working standard | yes | no | agent-01M982BSJRQMAR2H3SG253PP2R |
| chime preflight | yes | no | agent-01M9F1F02BH56ZEF7V0H199J3M |
| code review instrument | yes | no | agent-01M9EVDYJ3ZXX0WJ59X96VWKDN |
| header-asserting transport | yes | no | agent-01M9EQJEK3TBPGGB6XAJG3TW2M |
| methodology generator | yes | no | agent-01M9ET0JW79XNPQMKADNE84WD7 |
| object sweep 130 | yes | no | agent-01M9ESZHJYTYYZJNK06YNNYNJZ |
| read four Zoho report bodies | yes | no | agent-01M9EWW46A71A8YY6Z0PCFX0KX |
| schema fuzzing instrument | yes | no | agent-01M9EV8MWW7GJ5BZRBRV2B99XA |
| shopify and temu | yes | no | agent-01M9ET6041JASAHD04SNP4KZFH |
| skills wave 2 | yes | no | agent-01M9EPE6M71R7RQF0CNCK04MD7 |

A lane in one record and not the other is a lane that half the estate can see. It is joined here so it cannot be lost, and the two records still need to agree on it.

## Off the board - taken off with the reason, not deleted

A lane here is registered in `_knowledge/lanes-registered.json` with `not_in_use`: a date and the fact that leaves it with neither an agent nor a wake. It is not carried by the estate, so it is not counted as a lane, and it is not deleted, because a lane that disappears without a record is the failure this file exists to stop.

| lane | project | since | why it has neither an agent nor a wake |
| --- | --- | --- | --- |
| Aswatson estate map | aswatson | 2026-12-10 | no agent is live on it: it has a lane of its own only so its rows stop being read as the programme's, and nothing is being worked on it |
| Chat memory keeper | estate | 2026-12-09 | dormant since 2026-12-09: the agent this row names is not in the live roster, and the freshness rule it enforced now lives in the freshness gate's own header; last run 2026-12-09 09:30 |
| Class axis | estate | 2026-12-09 | dormant since 2026-12-09: the agent this row names is not in the live roster, so nobody is on the lane and nothing brings it back; its task row records its last run 2026-12-09 03:50 |
| Harness gate | estate | 2026-12-09 | dormant since 2026-12-09: the chain is green at its last head and the push runs it (scripts/gate-loop.py on every push), so nothing needs an agent on it; its task row records its last run 2026-12-10 05:43 |
| Method and target pipeline | estate | 2026-12-08 | unowned since 2026-12-08: the agent it was reassigned to, agent-01M9B79Z3HM90N23HW4F5MJYD5, was deleted, so the row would be naming a dead id; the METHOD half is the lifecycle lane's item; last run 2026-12-10 08:46 |
| Okx lane | okx | 2026-12-07 | dormant since 2026-12-07: OKX-1 closed dead on the programme's own clause OK-EX-23, the target is closed, no further OKX row opens, and its agent completed that day; last run 2026-12-10 00:05 |
| Shopify candidate lane | shopify | 2026-12-09 | dormant since 2026-12-09: parked by main's ruling, and the agent this row names is not in the live roster, so nothing brings it back; its task row records its last run 2026-12-10 08:03 |
| Small tasks pool | estate | 2026-12-09 | dormant since 2026-12-09: the agent this row names is not in the live roster, so nobody takes tasks off it; its task row records its last run 2026-12-08 18:00 |
| Stack library | estate | 2026-12-08 | dormant since 2026-12-08: reassigned to agent-01M9B8CK7106MFZH0GW6EK1BP9, which is not in the live task list; its task row records its last run 2026-12-10 07:32 |
| Superdrug OAuth and client family | superdrug | 2026-12-10 | no agent by design: the token endpoint sits inside the app session lane and the OCC authz inside the api lane, so it is registered with no agent rather than attached to either |

## What each lane owns

Ownership is per file, not per directory: the rule and its two collisions are carried at the foot of this file. This table is the same record, generated, so a file cannot be owned by a lane that no longer exists without the row saying so.

| lane | project | owns (files) |
| --- | --- | --- |
| Superdrug evidence pack | superdrug | programmes/superdrug/03-evidence/ |
| Superdrug fixture lane | superdrug | the Superdrug candidate rows in submissions/_QUEUE.md (F1 to F14, and F17); programmes/superdrug/SYSTEM-MAP.md stays the System map lane's |
| Superdrug target lock | superdrug | _knowledge/targets/superdrug/MEASUREMENTS.md (claimed 2026-12-07 by the knowledge lane on this lane's behalf, because the file was unowned and the K-entry patch had nowhere to land) |
| System map | superdrug | programmes/superdrug/SYSTEM-MAP.md |
| Programme watch lane | aiven | programmes/aiven/ and the AV-1 row in submissions/_QUEUE.md; AV-1 was refused by his decision on 2026-12-07 and the row is dropped, so the lane carries no active target - it stays on Aiven, and the one-target rule means it does not re-open AV-1 or start a second row beside it |
| WPScan reply watch | wordpress-plugins | programmes/wordpress-plugins/WPSCAN-REPLY.md |
| Chain runner | mattermost | submissions/ (the packages, _QUEUE.md, HOLD-NOT-FILED.md) and the programmes/mattermost/ evidence for its chain |
| Agent mail notification manager | estate | _shared/AGENT-MAIL-*.md when the lane starts recording each forwarded notice |
| Class knowledge | estate | _knowledge/classes/knowledge/ (_knowledge/classes/knowledge/INDEX.md, MEASURE.md, SQLI.md, SSRF.md, IDOR-ADMIN.md, INJECTION-FAMILY.md, REQUEST-SMUGGLING.md, CACHE-DESYNC.md, BUSINESS-LOGIC.md, MASS-ASSIGNMENT.md, RACE-CONDITIONS.md); _knowledge/GAPS.md (moved 2026-12-09 from the Stack library row, whose agent is gone from the live list; see the commit message for that move) |
| Commitments upkeep | estate | COMMITMENTS-*.md, FINISH-LINES.md |
| Daily attempts lane | estate | programmes/*/attempts/ - one host a day, worked against the class library |
| Entry files | estate | BOOT.md; _knowledge/CONTRACT.md; the read order in AGENTS.md and in section 2 of _knowledge/CONTRACT.md |
| Estate memory audit | estate | _knowledge/AUDIT/ findings from that audit |
| From finding to paid | estate | the axis it was given, _knowledge/economics/; if its first commit lands elsewhere it amends this row in the same commit |
| Front-door defect list | estate | _shared/FRONT-DOOR-DEFECTS-2026-12-09.md (the cold-read worklist, landed with two classes added) |
| His words: chat to files | estate | chat-memory/EVERYTHING_HE_ASKED.md in Tawffik/agent-reference, branch chat-memory-seed |
| Instinct-to-Instinct | estate | _shared/I2I-*.md when the lane starts recording each accepted request |
| Knowledge quality audit | estate | _knowledge/AUDIT/, claimed 2026-12-07: QUALITY-AUDIT.md, PATCHES.md; no row files |
| Lifecycle and push | estate | AGENTS.md (the entry point; content changes arrive as main's patches and land here), programmes/_INDEX.md, programmes/JOINT-PLAN.md (the plan's registry keeper), programmes/SRA-INVENTORY.md, programmes/superdrug/00-brief/TEST-ACCOUNTS.md (claimed 2026-12-07 by the lifecycle lane for the account-E entry, because no row owned the file and it recorded only C and D while the lane-2 run of that afternoon used E; the claim covers the fixture table and the notes under it, nothing else in the brief), programmes/CAPABILITY-GAPS.md and programmes/superdrug/KNOWLEDGE.md (both claimed 2026-12-07 by the lifecycle lane for one edit each, because no row owned either file and the K37 id range in each was stale; the edit is the range only, and the claim ends when a register owner or a programme lane claims the row), programmes/wordpress-plugins/KNOWLEDGE.md (claimed 2026-12-07: the programme-by-class facts the target files would otherwise carry one at a time), programmes/superdrug/09-sqli/harness/ (claimed 2026-12-07 by the lifecycle lane, because no row owned it and the change could not wait: the guard read a hand-kept scope.txt copy of the scope, the scope decision removed derived copies, and the reader had to be fixed before the copy could go. The claim ends when a harness lane claims the row; the alternative was a blocker with no owner), _knowledge/EXCLUSIONS-AUDIT.md (claimed 2026-12-07: the register-versus-page measurement main asked for at 15:41, because no row owned it; it measures and names the short registers and the register's own lane applies the fix),, _shared/SELECTION-RULE.md (claimed 2026-12-07: the gates a target passes before a lane opens, written after rule 55 refused a WordPress lane main had approved fifteen minutes earlier), programmes/wordpress-plugins/ (claimed 2026-12-07: the lane is closed on rule 55 and the path is unowned, so the closed record, the 199-package census and the register live with the lifecycle lane until a rule change reopens it),, STATE.md, _registry.md, _knowledge/LANES.md, the sync run and the .sync-state.json it writes, and the commit and push for any lane that cannot push itself |
| Mailbox reply sweep | estate | the morning's sweep record, _shared/MAILBOX-SWEEP-*.md |
| Next-action state file | estate | _shared/NEXT.md header and rules (claimed 2026-12-08 by the lifecycle lane, the day the file landed at 32a68f2a); every other lane owns its own row of the table and nothing else in the file |
| Owner directives | estate | _shared/OWNER-DIRECTIVES.md (claimed 2026-12-07: the dated record of his instructions, append-only; the rule prose in _shared/OWNER-RULES.md stays its own file and this one cites it rather than restating it) |
| Proactive value creation | estate | _shared/PROACTIVE-*.md when the lane starts recording each landed improvement |
| Radar board | estate | radar/BOARD.md, radar/board.json, radar/pool.csv, radar/radar_board.py; second artifact set, 2026-12-07: radar/PROGRAMMES.md, radar/programmes.json, radar/holdings.csv, radar/programme_board.py, radar/sources/ (the board's own copies of the two source documents) |
| Scenario corpus | estate | _knowledge/scenarios/ (SCENARIOS.md, CVES.md, README.md, IDEAS/*, HYPOTHESES.md) |
| Submissions ledger | estate | submissions/ |
| Working standard | estate | WORKING-STANDARD.md (the rules a report is judged against) |

## How a row is read

- **project** - the entry in `programmes/_INDEX.md` section 3, which is the index's own list of targets. **programme** - the platform that entry names in brackets.
- **surface** - the host families the programme's own record names: the `Covers` column of its `SCOPE.md`, then its `LEDGER.json` assets, then the hosts its scope file names repeatedly. For a lane that owns no programme, the path family it owns. A programme that names no host - an on-chain asset, a repository - says `unknown` rather than a host it does not have.
- **agent** - the agent the lane is bound to. `AGENT-TASKS.md` wins over `LANES.md` where they disagree, and the row shows what `LANES.md` said, because that is the cell that goes stale.
- **todo** - the open todo the agent is bound to, from the live todo list; `none` with the reason when there is none.
- **wake** - the agent's own wake schedule or subscription: its id and next fire, or `none`.
- **state** - `running` (live agent, a wake, an open todo), `idle` (live agent, a wake, no open todo: it will wake with nothing recorded to do), `no wake` (live agent, nothing re-arms it - rule 1), `finished` (the row names an agent the scheduler no longer holds), `no agent` (the row names no live agent, and the note says whether one was deleted or the lane is dormant, and when it last ran), `no lane` (the project is in the index and no lane carries it).
- **last recorded cell and result** - read from the programme's own record, `LEDGER.json` first and `STATE.md` after it. `unknown` is printed with the reason when neither exists, because a cell nobody measured and a cell measured clean must not look the same.

---

## Carried from the previous registry (not generated)

The rules below are not this script's output and are not regenerated: they are the estate's ownership, push and lease rules, carried forward from the previous `_knowledge/LANES.md` so a generated table does not delete a rule other lanes answer to. They belong in `_knowledge/CONTRACT.md` section 3; until they move, this file carries them. Where the text below says `below` or `this table`, the table it means is the generated one above: the lane rows it was written beside are the rows in `## The lanes`.

**Read `AGENTS.md` first: it is the entry point.** This registry is section 3 of `_knowledge/CONTRACT.md`.

The registry behind section 3 of `CONTRACT.md`. Ownership is **per file**, not per directory: a directory rule would not
have caught the two collisions of 2026-12-07, where one lane owned the rows of `classes/PRIMITIVES.md` and another owned
a column in the same table, and the same column shifted under both of them twice in one afternoon.

**Authority comes from the owner or from main, never from the file that wants the exception.** A lane may write a file it
does not own only when the owner cannot push it and main has routed that file to the writer; the writer names the owner in
the commit message, and the owner reviews the file on its next run and keeps or amends it. A file cannot grant itself a
writer, and a grant written by the lane that benefits from it is not a grant: on 2026-12-07 `programmes/aswatson/LANES.md`
wrote exactly that for itself, in the same commit that wrote the file, and the clause is struck here.

**One writer per file.** If a file is not in your row below, you send a patch to its owner and do not write it.

**The one exception, and it is about credentials, not accountability.** A lane may write a file it does not own when the
owner cannot push it - no token, no lease, no session at that hour. The writer says so in the commit message and names the
owner it is writing for, and the owner reviews the file on its next run and either keeps it or amends it. Ownership stays
with the row below: the exception moves who typed it, never who answers for it. It exists because on 2026-12-07 the rule
as first written blocked two files that had to be written the same night - a report directory under
`programmes/superdrug/04-reports/` and this registry itself - and a rule that turns a working lane into a blocker is not
protecting the record.

## The registry

**The registry is `_shared/LANE-REGISTRY.md`. This file is the map beside it.** On 2026-12-08 two files claimed the
registry role: this one, and a zero-track harness copy on the `bounty-dataset` branch whose header called itself the
authority. That choice was right about which copy to keep and wrong about what a registry is: a file cannot be the
registry and also carry its own total, because two totals is exactly how "how many lanes" came to have two answers on
the night of 2026-12-11. The count is in `_shared/LANE-REGISTRY.md`, generated by `scripts/registry.py`, and
`scripts/registry-counts.py` fails when any other file states a different one. This file says which lane owns which
file, and carries no count of its own. The zero-track copy points here too.

15:41, because no row owned it; it measures and names the short registers and the register's own lane applies the fix),, `_shared/SELECTION-RULE.md` (claimed 2026-12-07: the gates a target passes before a lane opens, written after rule 55
refused a WordPress lane main had approved fifteen minutes earlier), `programmes/wordpress-plugins/**` (claimed 2026-12-07: the lane is closed on rule 55 and the path is unowned, so the
closed record, the 199-package census and the register live with the lifecycle lane until a rule change reopens it),, `STATE.md`, `_registry.md`, `_knowledge/LANES.md`, the sync run and the `.sync-state.json` it writes, and the commit and push for any lane that cannot push itself | everything else | itself |

**One count, and it is not here.** How many lanes exist, how many are live and who is on each one is `_shared/LANE-REGISTRY.md`. This table counts ownership rows, which is a different question with a different answer, and it is not repeated as a number here: a reader who wants the lane count opens the registry.

Three rules the table follows, so a reader can extend it without guessing:

- **A directory is one lane's only when every file in it is that lane's.** `_knowledge/sources/captures/` is shared and
  stays shared: it holds one file per source, and the lane that adds the source owns that one capture file. Ownership
  is still per file; the directory is not claimed.
- **An agent id is the lane's identity, and a lane name is what its commits say.** A lane that changes its name keeps
  its row; a new agent taking over a lane is recorded here in the same commit as its first write.
- **A target's ledger follows its programme's lane.** `_knowledge/targets/<target>/PIPELINE.md` is the method lane's
  until a lane claims `programmes/<target>/`; the claim moves both files in the same commit, because the stage is set by
  whoever does the work. Until a programme lane exists, the method lane sets the stage from that programme's `STATE.md`
  and `LEDGER.json` and says so in the file's change log.

## Files more than one lane has written, and the decision


## A patch, in the form the owner can apply

```
file:      _knowledge/classes/PRIMITIVES.md
anchor:    the exact line or the three words either side of it
replace:   the exact text that goes in its place
why:       one sentence, and the source key or commit it rests on
```

The owner applies it in its next commit and replies with the sha. If the owner refuses, it replies with the reason and
the patch is not rebased over, re-applied or worked around in another file: the disagreement is the record.

## Claiming a file, and when a lane ends

- **An unowned file is claimed, not written.** Add your row here in the same commit as the first write, and say in the
  commit message that you claimed it.
- **When a lane expires, its files become unassigned.** The lifecycle lane records the date in this table; the files
  stay where they are, readable and citable, until a lane claims them. A claim re-checks the file against the library's
  admission rule before the next write, because the lane that wrote it is no longer there to be asked.
- **Changing this registry is the lifecycle lane's write.** Every other lane sends a patch.

## What binds each lane

The directives of 2026-12-07 (D-01 to D-17, `_shared/OWNER-DIRECTIVES.md` section `2026-12-07`) read the other way round:
one line per lane, so a lane knows what it answers to before it starts. Every lane carries at least one; a lane that could
not be bound to any directive would be a lane that should not exist, and this table is where that would have to be said.


D-02, D-05, D-14 and D-15 bind every lane by their own wording (do the whole job, re-audit every gap, best and most
certain shape, does this end in money); they are listed per lane only where they are the lane's defining instruction.

## Why this file exists

Twice today one lane's column landed on another lane's rows, and the second time cost a rebase and a commit whose
message described a change it did not contain. Neither lane was careless. Both were writing a file that two lanes
believed they owned, because the only rule we had was a directory.

## The push lane

Most lanes hold no token, so a lane that cannot push hands over a patch plus the command that runs it. The push lane
applies it on a branch, runs the tests, pushes, reads the hash back from the remote with `git ls-remote`, and sends that
hash to the lane. No lane reports a hash it has not seen at the remote, and the push lane is the only source of a landing
hash. A handover says which repository and which branch, and whether the change is a branch or `main`.

**A push is gated, and the gate runs before it, not beside it.** Push with:

    python3 scripts/push.py

It runs `python3 scripts/gate-loop.py --repo . --pre-push`, and only a clean exit from every gate lets the push
through: a gate that crashes, prints a traceback, exits 2 or cannot be found refuses it exactly as a red one does. It
also refuses a dirty tree and an empty commit message. There is no `--force`, no `--no-verify`, and no way to pass git
flags through - an argument line that can bypass the gate is the gate.

**Hooks are disabled in this environment, and that is a fact about the sandbox, not a setting to fix.** Git is
invoked here with `core.hooksPath=/dev/null` injected on the command line through `GIT_CONFIG_PARAMETERS`, which beats
anything written into the clone: `.githooks/pre-push` never runs, and reading `core.hooksPath` back tells you what was
written, not what will run. Every pre-push check in the estate is therefore decorative *unless a script runs it*, and
the only script that does is `python3 scripts/push.py`: it runs `scripts/push-base.py --check` against the remote tip,
then `scripts/gate-loop.py --pre-push`, then pushes. A lane that pushes with raw `git push` - `git push origin HEAD:main`,
a push to the URL, anything that is not this script - bypasses every gate in the list and the base check with them, and
git will not tell it so: a non-fast-forward is refused after the fact with no shas, and a force push is not refused at
all. On 2026-12-09 three commits were reported landed and were not on `main`; that is the shape of the hole, and the
answer is the script, not a hook.

On 2026-12-08 a lane ran `zt_gate`, read `rc=1`, and pushed anyway: the red was another lane's generated file left
stale, and the push went through because the verdict and the push were two commands a person ran in sequence.

**A push to the mirror.** Reading `Tawffik/hunt-method-layer` needs nothing beyond the connection the estate
already holds. Writing to it needs a credential, and there is one pattern. `tools vault write-file` copies the
vault's "GitHub token Tawffik - all repos" password into a mode-0600 file, the command that needs it reads it there
so it exists only for the length of that command, and the file and its directory are deleted as soon as the push
lands, leaving no `extraheader` in the clone's config. The value is never printed, never echoed where it would
show, and never written into a tracked file or a commit message.

A lane that invents its own way of holding that token - a tracked `.netrc`, a token in a remote URL, a token pasted
into a commit message - has broken the one rule the secret scan exists to enforce. The scope used is the token's
own: nothing wider is asked for, and nothing narrower is available.

Load, so the role can be sized rather than argued about: on 2026-12-07 one push lane took five handovers in two hours
(three radar artifact sets from one lane, one capability patch from another, one set of subdomain patches and JS-lane
attempts), all small, and a sixth was routed elsewhere. That is one lane's work. A second push lane is worth staffing when
handovers pass about four an hour, because each one costs a branch, a full gate run and a read-back.

## The browser is for target work

A cloud browser lease is for target work. Commits, edits and repo operations go through the push lane as a patch, never
through a browser editor: on 2026-12-07 one lane's only write path was the GitHub web editor and it silently failed to
commit an edit it nearly reported as landed.

A lane holding a saving browser says so in its report and says how long it will hold it, and releases at the last request.
An idle lease is released after 30 minutes and the session is lost, so holding one through write-up costs the next lane a
session for nothing.

A lane that opens a browser lease records it in the register when it takes it and releases it in the same run, and an
overdue lease is named in the loop output rather than quietly expiring. The register is `_shared/LEASES.json`, written by
`scripts/lease.py` (take, release, list, expire): one holder per thing, a second take refused by name, and the 30-minute
idle rule reported as stale rather than enforced by a timer.

## One host list of record

Three lanes carry their own host truth today and have diverged on which front door answers what. One file will own it.
Until it exists, every report names the file and the date its host list came from.
