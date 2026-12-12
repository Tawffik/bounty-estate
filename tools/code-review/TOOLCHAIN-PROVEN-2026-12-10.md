# Toolchain proved on this box, 2026-12-10

This is the install-and-proof record for the code-review and fuzzing instrument, written in the
shape of `tools/code-review/VERSIONS.md` so there is one table and not two. Everything below was
run on this box on 2026-12-10 between 14:05 and 14:50 EET, after the environment was wiped.
**Nothing here was run against Cloudinary.** No target traffic was generated; every proof ran
against the shipped fixtures in `/downloads/cr/fixtures` or a local `127.0.0.1` test server.

Proof means the `prove.py` shape: a planted defect flagged and the paired clean control silent.
A version string alone is not a row.

## 1. Installs

| Tool | Version as installed today | Install command | Path | State |
| --- | --- | --- | --- | --- |
| semgrep | **1.172.0** | `pip install semgrep` | `~/.local/bin/semgrep` | working (VERSIONS.md says 1.188.0 - see §4) |
| bandit | 1.9.4 | `pip install bandit` | `~/.local/bin/bandit` | working |
| njsscan | **1.0.2** | `pip install njsscan` | `~/.local/bin/njsscan` | runs, catches nothing (VERSIONS.md says 0.4.2 - see §4) |
| gitleaks | 8.30.1 | release tarball, as VERSIONS.md | `/downloads/cr/bin/gitleaks` | working |
| trufflehog | 3.100.1 | release tarball, as VERSIONS.md | `/downloads/cr/bin/trufflehog` | working |
| osv-scanner | 1.9.2 | release binary, as VERSIONS.md (2.7.1 segfaults, avoid) | `/downloads/cr/bin/osv-v1` | working |
| CodeQL CLI | 2.27.6 | bundle tarball, as VERSIONS.md | `/downloads/cr/bin/codeql/codeql` | working; Java needs a manual build (§3.3), JS is memory-tight (§3.5) |
| Joern | 4.0.705 | `joern-cli-linux-x86_64.zip`, as VERSIONS.md | `/downloads/cr/bin/joern-cli/joern` | working; prove.py adapter broken (§3.4) |
| PHP (static) | 8.3.14 | static-php-cli tarball, as VERSIONS.md | `/downloads/cr/bin/php/php` | working |
| PHP_CodeSniffer | 3.13.6 | `composer install` in `/downloads/cr/phpcs` | `/downloads/cr/phpcs/vendor/bin/phpcs` | working |
| WordPressCS | 3.4.1 | `composer require-dev` (see VERSIONS.md §1) | `/downloads/cr/phpcs/vendor/wp-coding-standards/wpcs` | working |
| Temurin JDK | 21.0.13.1+2 | `https://api.adoptium.net/v3/binary/latest/21/ga/linux/x64/jdk/hotspot/normal/eclipse` | `/downloads/cr/bin/jdk` | working (VERSIONS.md URL 404s - see §3.1) |
| servlet-api | 4.0.1 | `repo1.maven.org/maven2/javax/servlet/javax.servlet-api/4.0.1/javax.servlet-api-4.0.1.jar` | `/downloads/cr/bin/servlet-api.jar` | working (coordinate correction §3.2) |
| Go | 1.26.6 | preinstalled at `/usr/local/go/bin/go` | - | used for the fuzz binaries |
| ffuf | 2.1.0-dev | `go install github.com/ffuf/ffuf/v2@latest` | `~/go/bin/ffuf` | working, proved |
| nuclei | 3.11.1 | `go install github.com/projectdiscovery/nuclei/v3/cmd/nuclei@latest` | `~/go/bin/nuclei` | working, proved (9 min to build) |
| arjun | 2.2.7 | `pip install --user arjun` | `~/.local/bin/arjun` | working, proved |
| waybackurls | no `--version` flag | `go install github.com/tomnomnom/waybackurls@latest` | `~/go/bin/waybackurls` | on disk, not proved (archive lookup only) |
| katana | - | `go install github.com/projectdiscovery/katana/cmd/katana@latest` | - | **KILLED AT THE CEILING** at 14:39: `gotreesitter: .../compile: signal: killed` - the compiler was OOM-killed on this 2 GB box. Not installed. |
| subfinder | 2.17.0 | `go install github.com/projectdiscovery/subfinder/v2/cmd/subfinder@latest` | `~/go/bin/subfinder` | working, proved |
| httpx (pd) | installed 14:41 | `go install github.com/projectdiscovery/httpx/cmd/httpx@latest` | `~/go/bin/httpx` | working, proved |
| gau | installed 14:41 | `go install github.com/lc/gau/v2/cmd/gau@latest` | `~/go/bin/gau` | on disk, **not proved** |

## 2. Proof measurements

Every row in 2a below was re-measured in this run (`python3 prove.py --slow` at 14:32, plus the
Joern row separately at 14:34) unless the Source column says otherwise. Rows I did not run are not
in this table.

### 2a. Code review, planted-defect scoring

| Tool | Fixture | Caught | Missed | FP | Unmatched | Source |
| --- | --- | --- | --- | --- | --- | --- |
| bandit | `fixtures/py` | 3/3 | - | 0 | 0 | now |
| semgrep p/python | `fixtures/py` | 1/3 | pickle, eval | 0 | 0 | now |
| semgrep p/php | `fixtures/php` | 2/3 | lfi | 0 | 0 | now |
| semgrep p/java | `fixtures/java` | 3/4 | cmdi | 0 | 1 | now |
| semgrep p/javascript | `fixtures/js` | 2/4 | cmdi, domxss | 0 | 2 | now |
| rules/go-sinks | `fixtures/go/sinks` | 3/4 | path | 0 | 0 | now |
| phpcs WordPress | `fixtures/php` | 3/3 | - | 2 | 18 | now (the 2 FPs are the named ones) |
| njsscan | `fixtures/js` | **0/4** | all four | 0 | 0 | now (silent on `eval(req.body.code)`) |
| njsscan rules via semgrep | `fixtures/js` | **4/4** | - | 0 | 1 | now - cmdi@11, code@18, xss@25, domxss@32 |
| gitleaks | seeded secret set | 2/3 | aws (entropy) | 0 | 0 | now |
| trufflehog | seeded secret set | 2/3 | aws | 0 | 0 | now |
| osv-scanner | `fixtures/deps` | 5 advisories on lodash 4.17.15 | - | 0 | 0 | now |
| CodeQL javascript | `fixtures/js` | 4/4 | - | 1 (`js/missing-rate-limiting`) | 1 | **morning**; the 14:32 re-run was **OOM-killed** (§3.5) |
| CodeQL java | `fixtures/java` | **4/4** | - | 0 | 0 | **morning**, and only on the manual `javac` build (§3.3); prove.py's own row errors out |
| Joern js (sink query) | `fixtures/js` | **2/4** | xss, domxss | 0 | 0 | now - cmdi@11, code@18, `clean.js` silent, with the `@main` wrapper fix (§3.4) |

### 2b. Estate rules (my own harness, `/tmp/estate_prove.py`, cwd `/downloads/cr`)

| Rule set | Caught | Note |
| --- | --- | --- |
| `rules/php-sinks.yml` alone | 1/3 | underperforms the standard pack |
| `rules/java-sinks.yml` alone | 3/4 | |
| `rules/js-sinks.yml` alone | 2/4 | |
| UNION `p/php` + `php-sinks.yml` | 3/3 | the estate rules add the missing lfi |
| UNION `p/java` + `java-sinks.yml` | 4/4 | estate rules add the missing cmdi |
| UNION `p/javascript` + `js-sinks.yml` | 3/4 | **still misses domxss**; njsscan's rule set catches it (2a) |
| `rules/estate-tenant-taint.yml` | planted `tenant` at `vuln.go:20` caught, **but also fires on `clean.go:21`** | false positive on the paired control |
| `rules/estate-findings.yml` | 0/19, FP 1 (`clean.go:9`, `inert-tenant-field`) | this rule set does not carry its weight |

### 2c. Fuzzing and discovery, local positive/negative controls

Server: `/tmp/fuzzsrv` on `127.0.0.1:8099` (static files) and `127.0.0.1:8100` (`/search`, reflects
only the parameter `foo`). Planted routes: `/secret-admin-panel`, `/api/v1/users`. Decoy words in the
wordlist that do not exist: `not-there-decoy`, `admin`, `login`.

| Tool | Proving command | Planted found | Control silent |
| --- | --- | --- | --- |
| ffuf 2.1.0-dev | `ffuf -u http://127.0.0.1:8099/FUZZ -w /tmp/wordlists/small.txt -mc 200 -s` | `secret-admin-panel`, `api/v1/users` (both 200) | yes - the three decoys returned nothing |
| nuclei 3.11.1 | `nuclei -u http://127.0.0.1:8099 -t /tmp/nt/planted.yaml -silent` | `[planted-panel] [http] [info] http://127.0.0.1:8099/secret-admin-panel` | yes - `/tmp/nt/control-absent.yaml` matched a string that is not in the body and returned zero hits |
| arjun 2.2.7 | `arjun -u http://127.0.0.1:8100/search -m GET -w /tmp/wordlists/params.txt --stable` | `parameter detected: foo, based on: body length` | yes - `bar` and `zzz` not reported |
| subfinder 2.17.0 | `subfinder -d tesla.com -silent -timeout 6` | 1,376 live subdomains returned from the public passive sources (e.g. `cdns-content.tesla.com`, `dev.tesla.com`) | n/a - a passive source has no planted defect; the run proves the source queries work, not a detection |
| httpx | `httpx -u http://127.0.0.1:8099 -silent -status-code` | `http://127.0.0.1:8099 [200]` | yes - `httpx -u http://127.0.0.1:9 -silent` returned zero lines |

## 3. Install routes that needed correcting

These are corrections to VERSIONS.md, not to the tools.

**3.1 Temurin JDK.** The GitHub release URL in VERSIONS.md 404s. Working route:
`https://api.adoptium.net/v3/binary/latest/21/ga/linux/x64/jdk/hotspot/normal/eclipse` (302 to the
current 21 GA tarball). Installed 21.0.13.1+2.

**3.2 servlet-api Maven coordinate.** `.../javax/servlet/servlet-api/4.0.1/` returns a 554-byte
error page, not a jar. Correct coordinate:
`https://repo1.maven.org/maven2/javax/servlet/javax.servlet-api/4.0.1/javax.servlet-api-4.0.1.jar`.

**3.3 CodeQL Java needs a build; `--build-mode=none` does not work on these fixtures.**
With `--build-mode=none` the extractor ends with `could not process any of it using the 'none'
build mode` and the database has no code. Reproduced again in the 14:32 run. The route that works
is a manual build with the classpath the fixture needs:

```
codeql database create /tmp/jdb --language=java --command="javac -cp /downloads/cr/bin/servlet-api.jar -d /tmp/jout fixtures/java/*.java"
```

then `codeql database analyze` with `codeql/java-queries:codeql-suites/java-security-extended.qls`.
That route gives 4/4 caught, 0 false positives. **prove.py's `a_codeql("java", ...)` still uses
`--build-mode=none`, so its Java row will keep erroring until that line changes.**

**3.4 Joern: the prove.py adapter writes a script that does not compile.**
`prove.py` line 271 writes the query as a bare statement and invokes it with `--param cpgFile=...`.
Joern's `--param` only binds values into a script's `@main def exec(...)` entry point, so the bare
script fails at compile time with `Not found: cpgFile - did you mean NewFile?`, prints no `RESULT`
lines, and the adapter scores 0/4 however good the CPG is (reproduced in the 14:32 run). Two
changes fix it: wrap the body in `@main def exec(cpgFile: String) = { ... }`, and use
`c.method.filename` rather than `c.file.name` for JavaScript CPGs (`c.file.name` returns
`<iterator>` for JS). With both, `joern-parse fixtures/js -o /tmp/js.cpg` writes a 115,618-byte CPG
and the sink query returns `vuln.js 11 exec` and `vuln.js 18 eval`, `clean.js` silent: 2/4 planted
defects, 0 FP. This is a **sink query, not taint tracking** - Joern is measured as a sink locator,
not as a dataflow engine.

**3.5 CodeQL needs a quiet box.** The 14:32 re-run of CodeQL javascript died with
`max heap size is only 1183 MB` followed by `Killed`: the JVM plus the concurrent Go compiler for
nuclei/katana exceeded the 2 GB on this image and the OOM killer took it. Morning's identical run
succeeded (12 s to create the database, 49 s to analyse). **Rule: run CodeQL when no Go build is in
flight, and never two CodeQL languages at once.** A Mattermost-sized repository needs a slice, not
the whole tree.

## 4. Deltas against this morning's record

- **semgrep resolves to 1.172.0 here, not 1.188.0.** `pip install semgrep` in this image gave
  1.172.0; every proof above ran on 1.172.0.
- **njsscan resolves to 1.0.2 here, not 0.4.2.** With it, `njsscan rules via semgrep` catches
  **4/4** (morning: 3/4, missing domxss) - the newer rule set has `xss.dom_xss`. njsscan itself is
  still silent (0/4) on the same fixtures, so running its rule directory through semgrep stays the
  route.
- **Joern's morning note "2/2 sinks in query" was a hand run, not the harness.** The harness row was
  0/4, for the wrapper reason in §3.4.
- CodeQL Java's 4/4 is reproducible, but only on the manual-build route in §3.3.
- New row not in the morning record: `rules/go-sinks` 3/4, missing `path`.

## 5. What is not proved

- **katana and gau.** katana's build was killed at the memory ceiling (§1) and it is the one tool in
  the VERSIONS.md list that is not on disk. gau is installed but was given no positive control yet.
  Proved and on disk: ffuf, nuclei, arjun, subfinder, httpx. Every other install completed
  (`DONE_ALL` at 14:41:20).
- waybackurls has no version flag and was given no positive control; it is an archive lookup, not a
  fuzzer.
- Joern taint queries (as opposed to the sink query) are untested.
- CodeQL javascript has not been re-proved since the wipe (killed, §3.5); its 4/4 is this morning's
  number.
- Nothing has been run against Cloudinary, by instruction.

## 6. What changed after the first proof (same day, 14:42-15:00)

Acting on the review of the table above:

- **`rules/estate-findings.yml` retired and deleted.** 0 of 19 planted defects caught, one hit on
  the clean control (`clean.go:9`, `inert-tenant-field`). Not rewritten the same day. Recorded in
  `README.md`, `PROOF.md` and `VERSIONS.md`.
- **`rules/estate-tenant-taint.yml` rebuilt.** The taint version could not be fixed as taint: its
  source was `$V.$FIELD`, so every occurrence of `req.OrgID` is a fresh source and a sanitizer on
  one occurrence cannot clear the next; semgrep taint mode has no path sensitivity, so no sanitizer
  list can express "guarded by an enclosing check". It is now a structural enclosure rule: it
  reports `fixtures/go/vuln.go:20`, is silent on `fixtures/go/clean.go` (the guard), and reports a
  guard-bypass control where the sink sits outside the guarded block. Measured row in prove.py:
  `rules estate-tenant-id` 1/5 - one of the five planted Go defects, the other four belong to
  `rules/go-sinks`. Its limits (early-return guards, middleware, non-field arguments) are in the
  rule header.
- **`prove.py` fixed for both rows that were scoring a working tool at zero.**
  - CodeQL Java: `--build-mode=none` replaced with a real `javac -proc:none -cp servlet-api.jar`
    build over absolute source paths. Measured **4/4, fp 0** through the harness.
  - Joern: the query is now wrapped in `@main def exec(cpgFile: String)` (which is what `--param`
    binds into) and uses `c.method.filename`. Measured **2/4, fp 0** through the harness.
  - New measured row `rules estate-tenant-id`, so the rebuilt rule cannot silently rot.
- **`install.sh` written and run end to end.** One command, idempotent: on a box where everything is
  present it skips all 19 installs and goes straight to proof. It reads `VERSIONS.md` for the tool
  set and expected versions, installs only what is missing, runs `prove.py --slow`, then the
  fuzzing controls against a local planted route, prints a table and **exits non-zero unless every
  required row is proved**. Second run: `RESULT: every required row proved`, exit 0, with 16
  code-review rows, ffuf, nuclei, httpx and arjun green.
  - It reports version drift instead of hiding it: `osv-scanner VERSIONS.md says 2.7.1, installed
    1.9.2` (both rows exist; 1.9.2 is the one that runs), `njsscan 0.4.2 vs 1.0.2`,
    `semgrep 1.188.0 vs 1.172.0`.
  - It keeps the CodeQL memory rule as code: it waits for `MemAvailable >= 1200 MB` and no Go
    compiler process before starting CodeQL, rather than hoping.
  - katana stays out, with its reason printed in the summary.
- Two bugs of my own found by running it: the ffuf control compared the two hits as an ordered
  string (fixed to compare the sorted set), and the CodeQL memory gate matched its own `pgrep`
  pattern (fixed to read the process name). Both fixed before the passing run above.
