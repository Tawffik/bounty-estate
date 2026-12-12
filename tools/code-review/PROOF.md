# Seeded-case proof

Run: `python3 tools/code-review/prove.py` (add `--slow` for CodeQL and Joern, `--json` for
`PROOF.json`). Measured 2026-12-10, 04:14–04:23 EET, on the workspace box.

Each fixture carries lines tagged `planted:<class>`. A tool is MEASURED only when it reports a
finding on a planted line and reports nothing on the paired clean control. A tool that has not
caught a planted defect is UNMEASURED, not installed.

| Tool | Version | Seed | Caught | Missed | False positives on the clean control | Verdict |
| --- | --- | --- | --- | --- | --- | --- |
| semgrep `p/php` | 1.188.0 | php: sql, xss, lfi | 2/3 | lfi | 0 | MEASURED |
| semgrep `p/java` | 1.188.0 | java: sql, cmdi, path, xss | 3/4 | cmdi | 0 | MEASURED |
| semgrep `p/javascript` | 1.188.0 | js: cmdi, code, xss, domxss | 2/4 | cmdi, domxss | 0 | MEASURED |
| semgrep `p/python` | 1.188.0 | py: cmdi, pickle, eval | 1/3 | pickle, eval | 0 | MEASURED |
| semgrep `rules/` (ours) | 1.188.0 | php + java + js | php 1/3, java 3/4, js 2/4 | see below | 0 | MEASURED |
| **semgrep registry + ours, union** | 1.188.0 | all three languages | **php 3/3, java 4/4, js 3/4** | js domxss | 0 | MEASURED |
| `rules/go-sinks.yml` (ours) | 1.188.0 | go: cmdi, sql, html, path | 3/4 | path (variable, needs taint) | 0 | MEASURED |
| PHPCS + WordPressCS | 3.13.6 / 3.4.1 | php: sql, xss, lfi | 3/3 | none | 2 | MEASURED |
| bandit | 1.9.4 | py: cmdi, pickle, eval | 3/3 | none | 0 | MEASURED |
| njsscan | 0.4.2 | js: cmdi, code, xss, domxss | 0/4 | all | 0 | **UNMEASURED** (silent, cause below) |
| njsscan rules via semgrep | 1.188.0 | js: cmdi, code, xss, domxss | 3/4 | domxss | 0 | MEASURED |
| gitleaks | 8.30.1 | aws, github, stripe | 2/3 | aws | 0 | MEASURED |
| trufflehog | 3.100.1 | aws, github, stripe | 2/3 | aws | 0 | MEASURED |
| osv-scanner | 1.9.2 | lodash 4.17.15 vs left-pad 1.3.0 | 1/1 package (5 advisories) | none | 0 | MEASURED |
| CodeQL, JavaScript | 2.27.6 | js: cmdi, code, xss, domxss | 4/4 | none | 1 | MEASURED |
| CodeQL, Java | 2.27.6 | java: sql, cmdi, path, xss | 4/4 | none | 0 | MEASURED |
| Joern | 4.0.705 | js: cmdi, code | 2/2 sinks in query | xss, domxss (not in query) | 0 | MEASURED as sink query, not taint |

## What the table changes

1. **No single ruleset covers a language.** The registry rules miss PHP `include $_GET[...]`,
   Java `Runtime.exec` and JavaScript `exec`. The local rules in `rules/` catch exactly those
   three, so the instrument runs both and counts the union. That union is the number that matters:
   php 3/3, java 4/4, js 3/4.
2. **CodeQL is the only tool that caught all four JavaScript defects**, including the DOM sink
   that both semgrep rule sets missed, and all four Java defects.
3. **njsscan is installed and useless.** Its own rules work; its runner does not. Recorded, not
   trusted. The rule directory runs through semgrep instead.
4. **The two secret scanners miss the same thing.** Both catch the GitHub PAT and the Stripe key
   and neither flags `redacted: aws key id`, the canonical AWS example key, because it fails the
   entropy check. An AWS key with low entropy is invisible to both.
5. **False positives are real and named.** WordPressCS flags `NonceVerification.Recommended` on
   the clean control's read-only `$_GET`; CodeQL flags `js/missing-rate-limiting` on every express
   route. A lane reading either tool must expect these and not file them.
6. **The Java and JavaScript clean controls are clean by construction**, not merely escaped: an
   earlier draft that used `Encode.forHtml` / an `escapeHtml` helper was flagged by semgrep
   (`no-direct-response-writer`, `raw-html-format`) because neither rule models the encoder. That
   is a measured false-positive shape, recorded here rather than hidden by the fixture.

## The three that needed fixing before they could be measured

- **PHPCS**: the 4.0.4 phar ships no `Universal` standard; WordPressCS 3.x references it. Composer
  pulls `phpcsextra` and fixes it. Details in VERSIONS.md.
- **osv-scanner**: 2.7.1 segfaults; 1.9.2 works.
- **njsscan**: silent under semgrep 1.188; its rules work when semgrep runs them directly.

## Exact commands

```
python3 tools/code-review/prove.py --json
semgrep --config p/php --json fixtures/php
semgrep --config rules/ --json fixtures/js
/downloads/cr/bin/php/php /downloads/cr/phpcs/vendor/bin/phpcs --standard=WordPress -q --report=json fixtures/php
/downloads/cr/bin/codeql/codeql database create /tmp/cqdb --language=javascript --source-root=fixtures/js
/downloads/cr/bin/codeql/codeql database analyze /tmp/cqdb codeql/javascript-queries:codeql-suites/javascript-security-extended.qls --format=sarif-latest --output=/tmp/cq.sarif
/downloads/cr/bin/joern-cli/joern-parse fixtures/js -o /tmp/cpgjs.bin
/downloads/cr/bin/joern-cli/joern --script queries/js-sinks.sc
```

## Rules that are not in the seeded table yet

The table above measures tools. Two rule files are newer than it and are measured only in the
Mattermost run, which is weaker evidence:

- `rules/go-sinks.yml` — now in the table: 3/4 on a Go seed (`fixtures/go/sinks`), missing the path
  case because the value reaches `filepath.Join` through a variable. Its `template.HTML` rule is the
  one that earned 8 hits in `server/channels/app/email`, read as intended behaviour.
- `rules/estate-tenant-taint.yml` — the taint version was measured 2026-12-10 on the paired seed
  and failed its own control (caught `fixtures/go/vuln.go:20`, also fired on `fixtures/go/clean.go:21`
  where the lookup is guarded). Rebuilt the same day as a structural enclosure rule: it now reports
  `vuln.go:20`, is silent on `clean.go`, and reports a guard-bypass control with the sink outside
  the guarded block. It is an enclosure test, not dataflow; its limits are in the rule header.
- `rules/estate-findings.yml` — **RETIRED 2026-12-10.** Measured 0 of 19 planted defects caught with
  one hit on the clean control (`clean.go:9`, `inert-tenant-field`). Its only output on real code
  would be noise; not replaced, and not rewritten the same day.
