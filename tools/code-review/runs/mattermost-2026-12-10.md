# Run: Mattermost, source review, 2026-12-10 04:23 EET

Target: `github.com/mattermost/mattermost` at `fbc2e25` (default branch, read 2026-12-10).

**This is a test bed, not a submission.** The estate closed Mattermost as a programme on 2026-12-09.
The run exists to answer one question: does the instrument find real sink shapes in real source? Its
value is what it proves about the instrument, and nothing found here is a candidate anyone can file.
WordPress is refused by owner rule 55, so the PHP half was not pointed at a plugin either.

Scope of the run: `server/channels/api4` (199 Go handler files, 101 scanned by semgrep before the
run window closed) and `server/channels/app` checked out but not scanned. Not scanned: `web/`
(TypeScript), `server/channels/store`, `server/enterprise`.

Command:

```
semgrep --config p/golang --config tools/code-review/rules/go-sinks.yml \
        --config tools/code-review/rules/estate-findings.yml \
        --json server/channels/api4
```

## Result

31 findings in 101 scanned files. One semgrep error (one file could not be parsed).

| Rule | Hits | Triage |
| --- | --- | --- |
| `estate.tenant-id-from-body` (ours) | 27 | **0 confirmed.** Every hit read is `c.Params.TeamId` from the URL path with a membership check in the handler (`getTeam` calls `c.App.GetTeam`, which enforces it). The rule is a syntactic match on "id from request into a repository call" and does not model the check. |
| `go.lang.security.injection.open-redirect` | 2 | **0 confirmed.** `channels/api4/image.go:45` redirects to `parsedURL.String()` only after `parsedURL.Host == siteURL.Host`, and only when the image proxy is enabled. The guard is on the line above. |
| `go.lang.security.audit.net.cookie-missing-secure` | 1 | candidate, not read yet |
| `go.lang.security.audit.crypto.math_random` | 1 | in `apitestlib.go` (test helper), not product code |

## What this run teaches about the rules, which is the point of running it

1. **A rule that encodes a hand-found bug does not transfer to source.** `estate.tenant-id-from-body`
   was written from the make.com cross-org refusal, a finding we made by hand. On 101 api4 files it
   produced 27 hits and zero true positives, all of one shape: a path parameter the handler then
   checks. The reason is structural, not a tuning problem - the thing that made the original finding
   was the *absence* of a membership check in a caller the rule cannot see. A syntactic pattern can
   only see the identifier moving; it cannot see the check that is not there. The rewrite is a taint
   rule with the membership lookup as the sanitizer, and its acceptance test is already fixed: it
   must go to zero hits on this same api4 slice. If it does not, it has moved the number, not fixed
   the rule.
2. **The Go sink map earned nothing on this slice.** No `exec.Command("sh","-c")`, no
   `fmt.Sprintf` into SQL, no `template.HTML` in `api4`. The handlers delegate to `app`, so the
   sinks live one layer down. The next run starts at `server/channels/app`.
3. **101 of 199 files scanned** in the window. Coverage is partial and recorded as partial.

## Next run, in order

1. `server/channels/app` with the same rule set (the sink layer).
2. Rewrite `estate.tenant-id-from-body` as a taint rule with the membership check as sanitizer, and
   re-run against this slice as its control: it must go to zero hits on `api4`.
3. CodeQL on Go needs a build (`go build ./server/...`); not attempted in this box.

## Addendum: the sink layer, server/channels/app (same night, 04:24 EET)

Command:

```
semgrep --config tools/code-review/rules/go-sinks.yml --config p/golang \
        --json server/channels/app
```

378 files scanned, 24 findings, one parse error.

| Rule | Hits | Triage |
| --- | --- | --- |
| `cr.go.template-html` (ours) | 8 | **0 confirmed.** Seven are the email renderer's intended design: `prepareTextForEmail` escapes with `html.EscapeString`, converts markdown to HTML and returns `template.HTML` (`channels/app/email/notification_email.go:130-141`); the rest wrap an already-rendered template body (`channels/app/email/email.go:653`). The cast is the point of the function, not a bypass of escaping. |
| `go.lang.security.filepath-clean-misuse` | 1 | **0 confirmed.** `channels/app/plugin_requests.go:158` cleans `r.URL.Path` *before* the prefix check, which is the safe order; the check then runs on the cleaned path and a `..` cannot survive it. |
| cookie-missing-secure / httponly | 9 | not read |
| websocket-missing-origin-check | 2 | not read |
| open-redirect | 2 | same shape as api4, guard on the line above |
| raw-html-format, missing-ssl-minversion | 2 | not read |

**What this addendum changes.** The Go sink map now earns hits (the template.HTML class), and the
first two read are both intended behaviour. That is the correct shape for a code-review lane: the
tool narrows 378 files to 24 lines, and a human reads 24 lines. It is not a finding count, and on a
closed programme it is not a candidate either - it is the proof that the map is wired to the source
and not to a fixture.

**Coverage is still partial.** 378 of 712 files in `server/channels/app` were scanned before the
run window closed; `server/channels/store`, `server/enterprise` and `web/` are untouched.

## Addendum 2: the taint rewrite, measured, and it failed (04:25 EET)

The rewrite is `rules/estate-tenant-taint.yml`: taint mode, source = any field named
`org|tenant|account|workspace|team_id`, sanitizer = `session.IsMemberOf($X)` (focus on `$X`) and
`$APP.GetTeamMember($CTX, $X)`, sink = any method call.

| Check | Result |
| --- | --- |
| Seed `fixtures/go/vuln.go` (body org_id straight into `repo.GetOrg`) | 1 hit — correct |
| Seed `fixtures/go/clean.go` (same flow behind a membership guard) | **1 hit — the sanitizer did not apply** |
| Control `server/channels/api4` (must be zero) | **555 hits** |

**What failed.** Two things, both structural. The source `$V.$FIELD` matches any field named
`team_id` anywhere in the program, including `c.Params.TeamId` and session values that never came
from a body, so the rule is broader than the one it replaced (555 hits against 27). And the
sanitizer did not clear the guarded flow in the seed, so the check it is supposed to model is still
not being modelled. A narrower source, `$V.$FIELD` inside a `json.NewDecoder(...).Decode(&$V)`
block, produced **zero** hits on the seed — the pattern-inside form did not bind the decoded
variable in semgrep 1.188.

**What that means.** The honest next step is not another semgrep variant. It is either a rule per
handler shape (the decode line and the field access spelled out) or Joern, where the data-flow
engine can carry the value from the decode call to the sink across function boundaries. Until one
of those is measured, `estate.tenant-id-from-body` stays as it is: recorded, and not trusted.
