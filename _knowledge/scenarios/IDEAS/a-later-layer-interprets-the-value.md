# Idea: a-later-layer-interprets-the-value

6 entries: INJ-06, INJ-07, INJ-09, CI-02, CVE-2021-44228, CVE-2022-26134.

## What the idea is

A value is validated or accepted as data by one component and then interpreted as source by a later one: a logger expanding lookups, a template engine rendering it, a filter library compiling it, a shell parsing it.

## The entries

| Id | Target | Surface | Precondition | What it adds to the idea |
| --- | --- | --- | --- | --- |
| `INJ-06` | Uber | email-template | one-account | A value is stored in one place and rendered in another, and the second place treats it as template source rather than data. |
| `INJ-07` | Mozilla Taskcluster | graphql | nothing | A filter library that supports $where turns data into code, and the schema validation around it validates shape, not effect. |
| `INJ-09` | GitLab | file-upload | one-account | The document being rendered supplied the renderer's configuration, so the untrusted input was not only the text but the options applied to it. |
| `CI-02` | GitHub Actions | build-pipeline | needs-code | The workflow's template engine substitutes attacker-controlled text into a shell script before the shell parses it, so the text is code. |
| `CVE-2021-44228` | Log4Shell | log-pipeline | nothing | Validation happened at the edge and the value was re-interpreted by a library two layers down, so the input was data to the code that accepted it and code to the code that logged it. |
| `CVE-2022-26134` | Confluence | detail-endpoint | nothing | An expression language was reachable from the request line itself, so the path was code and no authentication gate existed in front of it. |

## What varies, and what that tells you

**What varies.** Which layer interprets (log lookup, template engine, filter library, markdown options, CI template, OGNL in a path) and whether the value is stored first (INJ-06, INJ-09, CI-02) or passes straight through (INJ-07, both CVEs).

**What that tells you.** Storage adds a time gap that hides the sink from whoever validated the input, and it is why the email-template and wiki cases were missed for so long: the person who wrote the validation never saw the render. The pass-through cases are cheaper to test, one request with an expression in it, and the two CVEs show what the same idea looks like when the interpreter is a dependency the application never audited. Log4Shell and Confluence sit on this page for that reason: 2021 and 2022, one idea.

