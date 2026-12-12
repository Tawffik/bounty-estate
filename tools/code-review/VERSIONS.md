# Code-review instrument: versions and install commands

Installed 2026-12-10 on the workspace box (Ubuntu 22.04 image, unprivileged user, 2 GB RAM, 1 CPU).
Nothing here needs root. Every path below is the path the proof harness uses.

| Tool | Version | Install command | Path | State |
| --- | --- | --- | --- | --- |
| semgrep | 1.188.0 | `pip install semgrep` | `/home/sandbox/.local/bin/semgrep` | working |
| bandit | 1.9.4 | `pip install bandit` | `/home/sandbox/.local/bin/bandit` | working |
| njsscan | 0.4.2 | `pip install njsscan` | `/home/sandbox/.local/bin/njsscan` | **broken** (see below) |
| gitleaks | 8.30.1 | `curl -L .../gitleaks_8.30.1_linux_x64.tar.gz \| tar xz` | `/downloads/cr/bin/gitleaks` | working |
| trufflehog | 3.100.1 | `curl -L .../trufflehog_3.100.1_linux_amd64.tar.gz \| tar xz` | `/downloads/cr/bin/trufflehog` | working |
| osv-scanner | 1.9.2 | `curl -L .../v1.9.2/osv-scanner_linux_amd64` | `/downloads/cr/bin/osv-v1` | working |
| osv-scanner | 2.7.1 | `curl -L .../v2.7.1/osv-scanner_linux_amd64` | `/downloads/cr/bin/osv` | **segfaults on this box** |
| CodeQL CLI | 2.27.6 | `curl -L .../codeql-bundle-v2.27.6/codeql-bundle-linux64.tar.gz \| tar xz` | `/downloads/cr/bin/codeql/codeql` | working |
| Joern | 4.0.705 | `curl -L .../joern-cli-linux-x86_64.zip \| unzip` | `/downloads/cr/bin/joern-cli/joern` | working |
| PHP (static) | 8.3.14 | `curl -L https://dl.static-php.dev/static-php-cli/common/php-8.3.14-cli-linux-x86_64.tar.gz` | `/downloads/cr/bin/php/php` | working |
| PHP_CodeSniffer | 3.13.6 | `composer install` (see below) | `/downloads/cr/phpcs/vendor/bin/phpcs` | working |
| WordPressCS | 3.4.1 | `composer require-dev wp-coding-standards/wpcs` | `/downloads/cr/phpcs/vendor/wp-coding-standards/wpcs` | working |
| PHPCSUtils | 1.2.3 | pulled by composer | `/downloads/cr/phpcs/vendor/phpcsstandards/phpcsutils` | working |
| PHPCSStandards Extra | 1.5.1 | pulled by composer | `/downloads/cr/phpcs/vendor/phpcsstandards/phpcsextra` | working (supplies the `Universal` sniffs) |
| Temurin JDK | 21.0.13.1 | `curl -L .../OpenJDK21U-jdk_x64_linux_hotspot_21.0.13.1_2.tar.gz` | `/downloads/cr/bin/jdk` | required by Joern and by CodeQL's Java extractor |
| servlet-api | 4.0.1 | Maven Central | `/downloads/cr/bin/servlet-api.jar` | only for compiling the Java fixture |
| Go | 1.26.6 | preinstalled at `/usr/local/go/bin/go` | - | build tool for the fuzzing binaries |
| ffuf | 2.1.0-dev | `go install github.com/ffuf/ffuf/v2@latest` | `~/go/bin/ffuf` | working, proved 2026-12-10 |
| nuclei | 3.11.1 | `go install github.com/projectdiscovery/nuclei/v3/cmd/nuclei@latest` | `~/go/bin/nuclei` | working, proved 2026-12-10 (9 min build) |
| subfinder | 2.17.0 | `go install github.com/projectdiscovery/subfinder/v2/cmd/subfinder@latest` | `~/go/bin/subfinder` | working, proved 2026-12-10 |
| httpx | (pd, built 2026-12-10) | `go install github.com/projectdiscovery/httpx/cmd/httpx@latest` | `~/go/bin/httpx` | working, proved 2026-12-10 |
| gau | 2.2.4 | `go install github.com/lc/gau/v2/cmd/gau@latest` | `~/go/bin/gau` | installed, no positive control yet |
| arjun | 2.2.7 | `pip install --user arjun` | `~/.local/bin/arjun` | working, proved 2026-12-10 |
| waybackurls | no `--version` flag | `go install github.com/tomnomnom/waybackurls@latest` | `~/go/bin/waybackurls` | installed, archive lookup only |
| katana | - | `go install github.com/projectdiscovery/katana/cmd/katana@latest` | - | **NOT INSTALLED, on purpose** - the build was OOM-killed at the compiler on this 2 GB box (`gotreesitter: .../compile: signal: killed`). ffuf + nuclei + a route list is the fuzzing surface that matters. Do not retry without more RAM. |

## Three installs that did not work first time, with the cause

1. **PHPCS 4.0.4 + WordPressCS 3.4.1 from the phar is a dead end.** The 4.0.4 phar ships no
   `Universal` standard (`phpcs -i` lists PEAR, PSR1, PSR2, PSR12, Squiz, Zend only), while
   WordPressCS 3.0.0 and later reference `Universal.*` sniffs. The phar route fails with
   `Referenced sniff "Universal.WhiteSpace.CommaSpacing" does not exist`. The working route is
   composer, which pulls `phpcsstandards/phpcsextra` and with it the `Universal` sniffs:

   ```
   /downloads/cr/bin/php/php /downloads/cr/composer.phar install   # composer.json in /downloads/cr/phpcs
   ```

   and WordPressCS 3.4.1 requires PHPCS `^3.13.5`, not 4.x, so composer resolves 3.13.6.

2. **osv-scanner 2.7.1 segfaults** (exit 139) on this image before it reads a manifest. 1.9.2 runs.
   Pinned to 1.9.2 in the harness.

3. **njsscan 0.4.2 is installed but silently useless with semgrep 1.188.** It returns
   `No issues found` on a file with `eval(req.body.code)`. Its own rule fires when the same
   rule file is run through semgrep directly, so the defect is in njsscan's internal invocation,
   not in the rules. Until that is fixed, the harness runs njsscan's rule directory through
   semgrep instead (`njsscan rules via semgrep`), which catches 3 of 4 planted JavaScript
   defects. njsscan itself is recorded as UNMEASURED.

## Resource note

2 GB RAM and 1 CPU. CodeQL's JavaScript database on a two-file fixture takes 12 s to create and
49 s to analyse; the Java database 16 s and 44 s. Joern parses the same two-file JavaScript
fixture in 7 s and answers a sink query in 11 s including JVM start. A repository of Mattermost's
size will need a slice, not the whole tree, in this box.

## Corrections, 2026-12-10

Six corrections found while rebuilding this instrument after the environment was wiped. The rows
above are unchanged; these are the corrections, with the date, so the next person does not lose the
hour these cost.

1. **Temurin JDK URL 404s.** The GitHub release URL in the table is dead. Working route:
   `https://api.adoptium.net/v3/binary/latest/21/ga/linux/x64/jdk/hotspot/normal/eclipse`
   (302 to the current 21 GA tarball; installed 21.0.13.1+2).
2. **servlet-api Maven coordinate.** `.../javax/servlet/servlet-api/4.0.1/` returns a 554-byte
   error page, not a jar. Correct path:
   `https://repo1.maven.org/maven2/javax/servlet/javax.servlet-api/4.0.1/javax.servlet-api-4.0.1.jar`.
3. **CodeQL Java cannot use `--build-mode=none`.** The extractor ends with `could not process any
   of it using the 'none' build mode` and the database holds no code. The working route is a real
   build with the servlet jar on the classpath:
   `--command="javac -proc:none -cp <BIN>/servlet-api.jar -d <classes> <abs paths to *.java>"`.
   `prove.py` was changed to do this on 2026-12-10; it scores 4/4, 0 false positives.
4. **Joern's prove.py adapter was scoring a working tool at 0/4.** `--param` only binds into a
   script's `@main def exec(...)` entry point, so the bare query prove.py wrote failed to compile
   (`Not found: cpgFile`) and printed no `RESULT` lines. `prove.py` now wraps the query and uses
   `c.method.filename` (for JavaScript CPGs `c.file.name` returns `<iterator>`). Joern now scores
   2/4 sinks, 0 false positives, and that is a sink query, not taint tracking.
5. **semgrep resolves to 1.172.0 on this image, not 1.188.0.** `pip install semgrep` gives 1.172.0
   here; all 2026-12-10 measurements are on 1.172.0.
6. **njsscan resolves to 1.0.2, not 0.4.2.** With 1.0.2, running its rule directory through semgrep
   catches 4/4 planted JavaScript defects (0.4.2 caught 3/4, missing domxss). njsscan itself is
   still silent (0/4), so the rule-directory-through-semgrep route stays.

Two rule-file changes the same day, recorded here because they change what the harness measures:

- `rules/estate-findings.yml` was **retired**: 0 of 19 planted defects caught, one hit on the clean
  control (`clean.go:9`). Deleted rather than rewritten.
- `rules/estate-tenant-taint.yml` was **rebuilt**: the taint version caught `vuln.go:20` and also
  fired on `clean.go:21`, where the lookup is guarded. Semgrep taint mode cannot express "guarded
  by an enclosing check", so it is now a structural enclosure rule: `vuln.go:20` reported,
  `clean.go` silent, guard-bypass control reported. Its limits are in the rule header.

`install.sh` in this directory is the one command that reads this file, installs what is missing and
proves every row; it exits non-zero if a row is not proved.
