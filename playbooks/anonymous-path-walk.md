# The anonymous path walk: 238 paths into rows, with a reason attached to every one

**Field:** security and hunting. **Written:** 2026-12-10. **Last worked:** 2026-12-10 on Superdrug (`api.superdrug.com`,
OCC v2, Intigriti), 238 paths, 04:15-04:19 EET.
**Stale when:** a target's edge stops answering scripted callers the way this file describes, or a programme's rate
rule changes. Re-measure the transport step before trusting the rest.

This is a method, not a tool. The tool that ran it is `wordlists/fuzz_paths.py` and it is disposable; the order of
operations, the substitution convention and the dismissal rule are what transfer.

The walk answers one question per path: **does an unauthenticated GET reach the application, and if it does, what does
the application say.** It is not a fuzz run, it does not test the schema, and it produces no finding by itself. What it
produces is a surface with every row accounted for.

---

## Step 0 - The gate

Nothing here runs outside a programme's own scope file, read live and dated, with the host named in it. The RoE headers
go on every request including the ones that will 401: a User-Agent containing `intigriti`, `X-Intigriti-Username`, and
the programme's rate ceiling. On Superdrug/Savers that ceiling is 5 req/s; this walk runs at 1.5 req/s and that is
deliberate, not cautious - a burst produces edge refusals that cost more time than the rate saves.

GET only. This method has no write step and no body step (Step 6 says why that is a rule and not a preference).

## Step 1 - Transport first, or every row is a lie

Before the walk, prove the client can reach the application at all. On Superdrug the whole API looked unreachable from
a shell for two days because of one header:

| request | answer |
| --- | --- |
| `GET /api/v2/sd/configurations/group` with `Accept: application/json, text/plain, */*` | 200, 51,933 bytes |
| the same URL without an `Accept` header | 403, 417 bytes, Akamai "Access Denied" |

Same egress, same session, three seconds apart. Six requests in that shape, three paths, both directions, is enough to
settle it. If you skip this step you will write down a page of 403s that say nothing about the target.

**The dismissal rule, and it is the sentence to carry:**

> An application answer is a JSON object carrying a `message`. An edge answer is an HTML page with an
> `errors.edgesuite.net` reference and no JSON.

Those two are never ambiguous once you have both in front of you, and the whole walk is built on that.

## Step 2 - The twin control

Every run needs a path that cannot exist:

```
GET <base>/cache-versions/nonexistent-zzz   -> 404 {"errors":[{"message":"There is no resource for path /a..."}]}
```

If the twin answers like an application, the application is answering. If it answers like the edge, the edge is
answering and the run is a measurement of the edge. Run the twin at the start and at the end of the walk; if the two
disagree, the edge moved mid-run and the rows between them are unmeasured.

## Step 3 - The walk

One GET per path, serial, 1.5 req/s, no retries, no concurrency. Record for every row: path, status, byte count, body
sha, and the classification (app / edge / other). Stop on an edge refusal unless the run is explicitly a diagnostic;
the estate's rule is that after an edge refusal you stop, because a refusal is per-client and a burst extends it.

**The substitution convention.** Path templates carry `{param}` segments. Substitute every one with `1` (or the base
site id where the path names one), and record that you did. A substituted value produces a specific kind of answer, and
reading it correctly is most of the skill:

- **400 on a substituted parameter means the route exists and the value was rejected.** It is not a refusal and not a
  finding. It proves the route is registered, which is exactly what a path walk wants to know.
- **404 with a JSON error object means the route does not exist** (or the resource does not). Both are application
  answers and both are rows.
- **405 means the path exists and GET is the wrong method.** See Step 5 - this is the most expensive dismissal to get
  wrong, because it looks like a refusal and is actually a fact about your list.

## Step 4 - What a 200 means, and what it does not

A 200 is a row, not a result. Read the body and classify it before it goes anywhere:

- **Public content** (countries, store locator, sitemap, robots, empty collections). Closed negative. Say so.
- **Content the estate already holds.** Check before writing it up; on this walk 4 of 21 were already in the record.
- **A body that echoes something back** (a client IP, a debug field, a regex, a format string). These are the only 200s
  worth a second look, and they still need an authenticated pair before they are a claim.

## Step 5 - The four dismissal groups, with tonight's counts

238 paths. 165 carried as answers, 73 dismissed. The dismissals, each with the rule that dismissed it:

| count | what | why it was dismissed |
| --- | --- | --- |
| 36 | 405 | "wrong method" is a fact about the list, not the endpoint. The list carried paths without methods. |
| 29 | 400 | my own substitution. Route-exists evidence, nothing more. |
| 6 | 403 edge | dismissed only after the twin showed the edge answering; 4 of the 6 then closed in page context. |
| 2 | 501 | registered and unimplemented; nothing behind them to read. |

The 36 is the group that justifies the most care. Four wishlist rows answered 405 for GET, and later 405 for POST, PUT
and PATCH in page context, and only DELETE answered - which is how the dismissal was confirmed rather than assumed.

**Carry this into the list itself:** every path in an extracted surface records the methods it accepts and where they
came from. A path with no method recorded says so instead of defaulting to GET. A list without methods produces two
false rows - the 405 that reads as a refusal, and the write-only path that never appears at all.

## Step 6 - The body rule: a probe body can execute

This is the rule that keeps the instrument safe, and it came from a different lane on the same target: a well-formed
JSON object with unknown properties did not fail, it **wrote**. `agreements` answered 200, `carts` answered 201, and a
PATCH on `users` answered 200, all from a probe that was meant to be rejected.

So, before this instrument is pointed at any target:

1. **No object body, ever, on a path you have not read the schema for.** A GET walk sends no body at all.
2. If a body is genuinely needed to learn whether a route exists, **the parse-error probe is the only safe shape** - a
   body that is deliberately malformed (`{`, or `"`), so the server rejects it at the parser before any handler sees a
   field. A malformed body cannot create an object.
3. A 2xx to a parse-error probe is a finding in itself: it means something other than the parser answered.
4. Nothing that writes is sent without a named authorization, a read-back and a cleanup plan. On the wishlist family
   that meant: owner control first, one foreign attempt, read-back after each, nothing left behind.

The tool enforces 1 and 2: it refuses any method other than GET/HEAD/OPTIONS and refuses to attach a body, and it says
so in the refusal rather than silently dropping the body.

## Step 7 - The schema half, unproven

Schemathesis is installed (4.30.1, `python3 -m venv /tmp/fz && /tmp/fz/bin/pip install schemathesis`) and it was never
pointed at this target, because the spec is not reachable from the shell: `GET /api/v2/api-docs` answers the Akamai 403
even with the Accept header that unblocks everything else. It is page-context only and truncates at about 50 KB, so
reconstructing it needs roughly 25 ranged reads.

When a spec exists, this is the line:

```
schemathesis run /path/occ.json --base-url https://api.superdrug.com/api/v2 \
  --rate-limit 1/s --workers 1 --phases coverage,fuzzing \
  --header 'Accept: application/json, text/plain, */*' \
  --header 'X-Intigriti-Username: 0xtefasoliman'
```

Two things to know before running it. The Accept header is load-bearing: without it every case is an edge 403 and the
run reports 413 failures that mean nothing. And Schemathesis generates from the schema with Hypothesis strategies -
types, formats, enums, required fields, boundaries - so its cases are valid by construction with deliberate edge values,
not random bytes. Random mutation tests the parser; schema-driven generation tests the contract. They are different
findings and the second is the one worth having.

## What this method does not claim

- Nothing about the authenticated side. Every row here is anonymous; a session closes that wholesale, not row by row.
- Nothing about methods the walk did not send.
- No finding. A row is a row until it has a control and an impact statement, and the schema half stays unproven until
  a spec exists.
