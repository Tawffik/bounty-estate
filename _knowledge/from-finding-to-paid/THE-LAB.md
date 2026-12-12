# The lab: reproduce it on your own copy

A finding you cannot run again is not a finding, it is a memory. This is the stage that now blocks the Mattermost work and will block every closed-source target after it: four submission-ready reports moved from `ready` to `gated` on 2026-12-07 for one reason, no machine-runnable proof.

The rule this file defends is `WORKING-STANDARD.md` rule 3: done means reproducible by someone else from what you wrote, filed at a path, and honest about what you did not test. A triager who cannot reproduce it is a triager who closes it.

## 1. Why the lab is the gate, in our own case

`programmes/mattermost/STATE.md`, 2026-12-07: MM1 to MM4 moved from `ready` to `gated` with the note **"no proof file"**. The four reports stand as reports. What they lost is the thing that makes a filing imminent: a script another machine can run.

Where those four findings came from is the reason: not the local lab, but a live cloud instance, `https://bugcrowd-tawfik-2026.cloud.mattermost.com` (Mattermost Server 12.1.1, Playbooks 2.12.1, accounts `tawfiksoliman` and `zzmember3`). `STATE.md` carries the open question in its own words: **whether that instance still exists.** If it does not, none of the four can be re-run. A report whose only instance is gone is a paragraph asking to be believed.

That is the whole argument for this file. The local lab exists (`programmes/mattermost/tools/lab/`), it is good, and it was not the place the findings were taken from.

## 2. Standing up a local install from source

The Mattermost lab is the working recipe: `tools/lab/setup.sh` and `tools/lab/README.md`. It runs with no Docker, no root and no signup, on an Ubuntu 22.04 x86_64 sandbox, and it is idempotent.

| Step | What it does | The detail that makes it work where a package install would not |
| --- | --- | --- |
| Database | PostgreSQL 14 from Ubuntu 22.04 debs, **extracted user-space** with `dpkg -x` into `pgroot/` | no root, no service manager; `initdb`, `pg_ctl` and `psql` run out of the extracted tree with `LD_LIBRARY_PATH` set |
| Application | Mattermost Team 12.1.0 tarball from `releases.mattermost.com` | the version is pinned in the script (`MM_VERSION=12.1.0`), so a report can name it |
| Config | `config.json` rewritten in place: `ListenAddress` 127.0.0.1:8065, `EnableLocalMode`, `EnableTesting`, `EnableDeveloper`, Postgres data source, plugin uploads on | `EnableLocalMode` is what lets `mmctl --local` create users and channels without an SMTP server |
| Fixtures | users `sa` (system admin), `member`, `guest1`; team `lab`; channel `chan-c` public (all three) and `priv-p` private (sa and member only) | the two arms of every authorization test are built here, not improvised per test |
| Plugin backend | `mock_llm.py`, a deterministic OpenAI-compatible mock on 127.0.0.1:9100, driven by `rules.json` | this is the part worth copying: it drives exact tool-call sequences, so the test measures **the server's authorization boundary, not model behaviour** |

Two properties of that setup are what make it usable as evidence rather than as a demo. First, it is pinned: a version, a database version, a plugin version, all in the script. Second, it is repeatable: re-running `setup.sh` skips what exists, so a second reader gets the same estate.

## 3. What a repro script takes as an argument

The shape is already in the estate, in `programmes/aiven/findings/valkey-migration-host-filter/repro.sh`. Copy it.

- **Target as an argument, never baked in.** Aiven's takes `AIVEN_TOKEN` and `PROJECT` from the environment and names the service it creates. Nothing about the reader's account is hard-coded, so the script runs against their instance, not ours.
- **Stages, so a reader can watch it.** `create`, `wait`, `migration`, `filter`, `delete`, `summary`. A reader who wants to see the boundary without running the whole thing runs one stage.
- **Assertions, not output.** It "asserts the whole claim and cleans up after itself: exits 0 only when every assertion holds". A script that prints a wall of output and exits 0 regardless proves nothing.
- **It deletes what it created, before it exits.** The Aiven script deletes the service it made. A repro that leaves a service running is a bill and a cleanup task for the triager.
- **The same steps by hand, after the script.** Aiven's report gives the exact `curl` for the create, so a reader who will not run a stranger's script can still reproduce it in two minutes.

The two failure modes to design out: a script that depends on state we created earlier and no longer have, and a script whose success condition is "no exception". Both produce a green run that a triager cannot read.

## 4. A control arm and a test arm that differ in one variable

Every finding in this estate that reads as proven has this structure, and the ones that do not read as claims.

**Aiven, the filter.** Same request, one field changed: `127.0.0.1`, `127.0.0.2`, `localhost.localdomain`, `::1`, `127.1`, `0x7f000001`, `2130706433` all return 400 with their exact error strings; `169.254.169.254`, `10.0.0.1`, `0.0.0.0`, `metadata.google.internal`, `localtest.me` all return 200 `updated`. That table is the finding. The second control is the port: an open port returns `Protocol Error: b'HTTP/1.1 400 Bad Request'`, a closed one returns `Can't connect to the migration source`. Without the second control, "the service dialled it" is an inference; with it, the response is evidence.

**Mattermost, the identities.** The same object is requested three times, by `sa`, by `member`, by `guest1`. The arms differ in one variable, the caller, and the estate already builds all three in `setup.sh`. MM3 and MM4 are the two the state file flags as acceptance-risky (roughly 60/40 on MM3, "severity arguable" on MM4), and the arm that would settle either one, a team boundary actually crossed, is the arm the lab does not build. The reports say so rather than implying it.

**The test to apply before writing the report:** name the control arm and the variable. If the two arms differ in more than one thing, the result cannot be attributed to the finding.

## 5. When the product cannot be installed locally

Three shapes, all present in the estate, and each one changes what the evidence can be.

**A managed service.** Aiven for Valkey cannot be installed; the whole point is the provider's control plane. What replaces a local install is *your own instance of it*: a free-tier service in your own project, created and deleted by the repro, with the vendor's own blocklist as the control arm. That is what makes the Aiven finding runnable by a triager, and it is also its limit: the reader needs an account on the same provider.

**A closed-source estate.** The Superdrug work runs against a live hybris estate that nobody outside can install. There is no local arm at all, so every finding there rests on the live estate and on our own snapshots, and scope mistakes are unrecoverable after the fact. Four filings on that surface returned $0, and three of the eleven "invalid" verdicts on it are still unverified because the platform verdicts sit behind a login. A closed-source target is not a reason to skip the lab; it is a reason to check scope before writing, because the scope table is the only control you will get.

**A plugin inside a product.** Mattermost Playbooks is the case: installable only inside Mattermost, so the lab installs Mattermost and the plugin version. The local lab covers the server boundary and the plugin's routes; it does not cover a cloud instance's configuration, which is exactly the gap that produced MM1 to MM4 and then gated them.

**The other two states in the estate, for contrast.** `gitlab` maven-virtual-registry is live-verified and held on a design question, not on a lab. `mcp-use` is verified locally and ready. Neither is blocked by reproduction, which is why neither is gated.

## 6. What to do when it cannot be installed

- **Gate it and say why.** `gated: no proof file` is an honest state and it is better than `ready`. The queue should carry the reason, the instance, the version and the date.
- **Name the instance in the report.** A report that says "tested on my own free-tier service in project X, plan free-1, cloud do-sfo, on 2026-12-06" is reproducible. A report that says "tested" is not.
- **Keep the run artifacts, hashed.** `WORKING-STANDARD.md` rules 10 and 11: a finding that needs visual evidence gets a recorded video, shipped with its proxy log and a passing `verify/verify.json`; every file a finding relies on is named, hashed with sha256 and linked. The fourteen stills named in MM1 and MM2 exist nowhere, which is a defect the gate caught late.
- **Do not file without it.** The alternative is a report that asks a triager to trust a screenshot of an instance that may no longer exist, and our record already shows what a programme does with a claim it cannot check.

## 7. What this cannot tell you

- **Whether the Mattermost cloud instance still exists.** `STATE.md` lists it as an open question. Until someone checks, the four reports cannot be re-run, and no amount of local lab work changes that.
- **How long a lab takes to build.** No time is recorded against `tools/lab/`, so nothing here estimates the cost of doing this for the next target.
- **Whether the mock-LLM pattern generalises.** It is proven for a plugin whose backend is an LLM; for a product with no such component the equivalent is a scripted client, which the estate has not built yet.
- **What a triager does with a repro they cannot run** because it needs a paid account or a licensed edition. The Mattermost Enterprise-gated Agents items were never tested for that reason; they are untested, not clean.
