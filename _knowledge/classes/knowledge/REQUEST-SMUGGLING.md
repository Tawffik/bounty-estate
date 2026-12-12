# Request smuggling and desync - the request that worked, the test that closes it, and what the paid report had

Read this before the first request on a target behind a CDN, a load balancer or a gateway, and before any claim about
"the edge" from a response header alone. Smuggling is a disagreement between two parsers about where a request ends. The
technique rows are `C14` and `C15` on the class axis; this file is the request, the probe that tells you whether the
disagreement exists at all, and the verdict.

**Ids here are local to this file** (`SMUG-1` onwards) and do not consume the class-axis `C` space. Nothing here was sent
to a target: every Shape cell is quoted from a stored capture, and `Tested against` stays blank until a lane measures one.

## 1. The falsifier: what closes desync on a host

Two parsers that agree cannot be desynced, and the cheapest evidence that they agree is a probe pair rather than a payload:

1. **The front end and the back end answer differently to the same malformed shape.** A request with a version string the
   back end rejects answers `505` from one and `400` from the other; a `Transfer-Encoding` the front end ignores and the
   back end honours answers differently again (`SMUG-3`). One answer everywhere is one parser, and the class closes.
2. **The connection is reused.** A desync needs the front end to hand the same backend connection to a second client. If
   every response closes the connection, tunnelling may be possible and cross-user smuggling is not, which is the
   distinction the published writeup had to make before it could claim impact.
3. **A second client sees the effect.** The proof is a clean request from a different address receiving an answer that was
   built for the first - a `Location` header, a queue entry, a poisoned response (`SMUG-2`).

**What closes it:** the probe pair answering identically, or a host that closes the connection on every response. Write
`unmeasured` where the probe could not be sent at all: a 400 from the edge on a malformed request is the edge rejecting
the shape, not the two parsers agreeing, and the difference is the whole class.

## 2. The requests that worked

| ID | Primitive | Class | Precondition it needs | Shape, where the source gives one | Provenance | Source | Tested against | Result |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| SMUG-1 | CRLF in the request target, so the second line becomes a header the back end reads | parser differential / CDN | A front end that normalises the path and passes the raw target to the origin, or the reverse. The published case reached response-queue poisoning | [A: X18 "GET /%20HTTP/1.1%0d%0aContent-Length:%20X%0d%0aX:%20x HTTP/1.1" captures/x18-ps-crlf-desync.md] - the target carries a request line, a `Content-Length` and a header after the URL-decoded CRLF. The control is the same request without the encoded CRLF, which answers normally | F | X18 V 2026-08-05, X115 O fetched 2026-12-10 | - | - |
| SMUG-2 | An ambiguous `Content-Length` with a second request in the body, and the origin's redirect built from the smuggled URL | parser differential / CDN | A CDN that accepts a malformed `Content-Length` and an origin whose redirect can be influenced by an absolute URL inside the body | The malformed request ends with a smuggled request line: [A: X19 "GET http://d3d-ejdwaudvfxgqfkbq.z01.azurefd.net HTTP/1.1" captures/x19-smuggling-front-door.md] carried inside the body of the POST. A clean request from another network then receives a `Location` pointing at that host | F | X19 O 2026-05-30, X104 V 2025-10-14 | - | - |
| SMUG-3 | The two-probe test that says the parsers disagree, before any payload is spent | parser differential / edge | Any host behind an edge, and a malformed request the lane can send twice with different shapes | The published probe pair answers with different layers: a bad version string draws [A: X18 "HTTP/1.1 505 Version Not Supported" captures/x18-ps-crlf-desync.md] while an unknown transfer coding draws `501`. Two different codes from two different components on the same host is the disagreement; one code everywhere is one parser | D | X18 V 2026-08-05 | - | - |
| SMUG-4 | The oracle is a deterministic redirect: any change in its `Location` is the smuggle showing through | parser differential / CDN | A host whose baseline response is a fixed redirect, so a changed header cannot be explained by application behaviour | No request is printed for this one; the source states why the oracle works: [A: X19 "any change in the `Location` is difficult to dismiss as normal application behavior" captures/x19-smuggling-front-door.md] The row is the choice of observable, and it is the step most lanes skip | D | X19 O 2026-05-30 | - | - |

## 3. What separated the paid report from the unpaid ones

**Smuggling pays when the impact crosses a user boundary, and the class is small.** `X71` records 300 disclosed reports
carrying it and 38 with a public bounty. The published writeups say why the number is small: most findings are blind, the
effect is on a queue nobody can read, and the report ends up describing a parser disagreement rather than a stolen
response.

**What the paid ones had.** In `SMUG-2` the chain ended in a header returned to a *different* client, which is a
cross-user impact a triager can reproduce from two networks. The writeup also records the check that made the claim
honest: the authors first took it for tunnelling, then showed that with enough connections the responses did cross users
(`X18`). That correction is the difference between a report that closes and one that pays.

**What the unpaid ones look like.** A `400` from the edge on a malformed request, reported as a smuggle. That is a report
on the edge's input validation, and it is the shape our own record shows being closed on significance rather than on
technique (`_knowledge/from-finding-to-paid/TRIAGE.md` section 7).

**What the sources do not settle.** No capture here pairs a paid smuggle with an N/A on the same host, and neither
writeup publishes a program's triage reasoning. The separation above is read from what the paid reports contained.

## 4. Reach on a stack we have already mapped (rule 71)

| Where the boundary is | Rows on our stacks that reach it | The first request on a mapped target | What the answer tells you | Tested against |
| --- | --- | --- | --- | --- |
| A commerce platform behind an edge | hybris-occ 40 (desync the edge and the origin) | The probe pair in `SMUG-3` on a static path, then the same pair on an API path | Two codes from two components opens the class; one code everywhere closes it, and the next candidate is a different host in the same estate | superdrug, 2026-12-07: Mixed, and both halves recorded: one row for the register (two pre-production environments answering anonymously on the production wildcard, with their production twins as controls), two closed negatives (the anonymous appointment-summary endpoint returns no p. (2026-12-07-lane04-hosts.md) |
| A platform that proxies to a console | hybris-platform 9 (reach the console from a permitted prefix) | The permitted prefix with a traversal, then with a normalised path | A different body for the two is a path-handling difference, which is the same family as a parser difference and the same probe answers it | - |
| Any host behind a CDN with a deterministic redirect | the estate's own redirect surfaces, and `SMUG-4`'s oracle | The baseline redirect twice, then the malformed request | A changed `Location` on a clean follow-up request is the smuggle; an unchanged one is a closed host | - |

## 5. What this file does not hold

- **No CL.TE or TE.CL request with a method and a path.** Both published requests in this file are the CRLF and the
  malformed-length variants; the classic pair is described in the sources and not printed as a request in either capture.
  A lane that needs it reads the source rather than borrowing a shape from a list.
- **No measured host: 0 of 4 rows.** Read at b61f1b43 on 2026-12-09: no attempt file on the estate carries a `Content-Length` or
  `Transfer-Encoding` probe, and no finding or report holds a two-component answer. The probe pair is the first thing to run and
  it needs a host behind an edge; no run on the estate has sent it.

<!-- knowledge-class-axis:begin - generated by scripts/knowledge-class-axis.py from _knowledge/classes/PRIMITIVES.md; do not edit -->
## 6. The class-axis rows for this family

The axis holds 2 rows for this class. Generated from `_knowledge/classes/PRIMITIVES.md` so a lane
does not have to know the axis to find them; the sections above teach how to work them, and each
row's own `Tested against` cell says what has been measured on it.

- `C14` - parser differential / HTTP - Header injection upgraded to a desync worm
- `C15` - parser differential / CDN - The edge and the origin disagree about the request boundary, and the redirect is built from the smuggled URL

<!-- knowledge-class-axis:end -->
