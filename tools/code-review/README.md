# tools/code-review

The code-review half of the instrument. Fuzzing is the sibling lane; this one reads source.

**What it is.** Nine tools, a sink map, a rule set that encodes findings this estate has already
closed, and a seeded-case harness that measures each tool against planted defects before any lane
trusts it.

**Layout.**

| Path | What it holds |
| --- | --- |
| `VERSIONS.md` | exact version, install command and path for every tool, plus the three installs that needed fixing |
| `SINK-MAP.md` | source-to-sink pairs for PHP, Java, JavaScript and Go |
| `rules/` | semgrep rules: `php-sinks.yml`, `java-sinks.yml`, `js-sinks.yml`, `go-sinks.yml`, `estate-tenant-taint.yml` (rebuilt 2026-12-10 as a structural enclosure rule; the taint version false-positived on its own control). `estate-findings.yml` was measured at 0/19 planted defects with a hit on the clean control and retired the same day |
| `fixtures/` | seeded defects and their clean controls, tagged `planted:<class>` |
| `prove.py` | the harness: runs every tool against every seed and prints the table |
| `PROOF.md` | the measured table, the exact commands, and the rules that are still unmeasured |
| `runs/` | real-target runs, with triage and the negatives |

**How a lane uses it.**

1. Run `python3 tools/code-review/prove.py` before a review. A tool that has dropped to UNMEASURED
   is not used.
2. Run the registry rules and `rules/` together; the union is the measured coverage (see PROOF.md).
3. Every hit names the rule, the file and the line. A hit is a candidate for a human read, not a
   finding.

**The rule-55 boundary.** `_shared/OWNER-RULES.md` rule 55 refuses WordPress as a target ("WordPress
is not a target. No lane proposes it", Telegram `70991793`, 2026-12-07 02:52 EET), and `radar/BOARD.md`
G0 refuses the WordPress pool on it. The PHP half of this instrument is therefore built and
measured but **not pointed at a WordPress plugin**. It is here for PHP source that arrives from a
target the rules allow. A lane that wants to run it on a WordPress plugin needs the owner's word
first.

**Measured limits.** 2 GB RAM, 1 CPU in this box. CodeQL and Joern run on slices, not on a whole
repository the size of Mattermost.
