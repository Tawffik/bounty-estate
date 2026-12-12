# Provenance sample - twenty rows re-judged against their own captures, 2026-12-09

The `Provenance` column is checked for structure and recounted, and neither check asks whether a letter is the right
letter for its row. That gap was recorded in `programmes/CAPABILITY-GAPS.md` section 4 on 2026-12-09, and the owner
approved a sample of twenty rows the same morning, to come after the push and not in front of it. This is the sample.

## The result in one line

Twenty rows, twenty letters hold. The hole is in the definition, not in the grades: the letter `D` is described as
resting on "a vendor's own description", and nothing in the estate says whether a vendor's own advisory that prints the
reproduction is that, or is an `F` because it prints a request a lane can send.

## Method

- Population: 153 rows that carry a `Provenance` cell, 67 on the class axis (`classes/PRIMITIVES.md`) and 86 across the
  ten stack files the wiring check globs.
- Sampling: deterministic, by file order, one fixed stride per letter and axis - class `F` every eighth row, class `D`
  every fifth, class `P` every second, stack `F` every second, stack `D` every thirteenth, stack `P` every twentieth -
  with the first hit of each kept and duplicates dropped, to twenty rows. The two rows named when the gap was recorded,
  `C2` and `C67`, were fixed as rows 1 and 2 whatever the stride produced, so the two boundary cases are in the sample.
- Re-judging rule: the three definitions, quoted from `classes/PRIMITIVES.md` and applied to what the capture at the
  row's anchor key actually prints. `F` is a request or payload quoted from a source the reader can open; `D` is a
  sendable shape whose claim rests on a vendor's own description or on a source the row calls second-hand; `P` is a
  reading order with nothing to send.
- Not judged: whether the claim is true, whether the row has been tested here, or whether the shape is a good use of a
  lane. A row can be lettered correctly and still be wrong about the world, and this sample says nothing about that.
- Every capture was read at the path the anchor names. Where the anchor's key differs from the first key in the row's
  `Source` cell, the anchor's key is the one that decides, which is why stack row 8 was read in S14 and not in S13.

## The twenty rows

| # | Row | Axis | As it stands | What the capture prints | Supports | What the difference would change |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `C2` | class | `F` | X2, the vendor's own advisory, prints the reproduction: `tools/call` on `/mcp` answers 403, the same payload on `/sse` answers 200 with the backend executing, and the middleware source shows why | `F` | nothing on this row; it is the boundary case, see the definition below |
| 2 | `C67` | class | `D` | X89, our own run: 422, 137 bytes, the two required fields named, nothing created, and no URL in the request; the route itself comes from the application's own bundle (S103) | `D` | nothing; an `F` here would tell a lane a source printed a request that was ours |
| 3 | `C1` | class | `F` | X1 prints `req -> tools/call jira_get_issue {"issue_key": "SEC-1"}` with the `tools/list` control that omits the tool | `F` | nothing |
| 4 | `C11` | class | `F` | X15 prints `GET /targeted-path?pwn=... HTTP/1.1` with the `Rsc: 1` and `Content-Type` headers it used | `F` | nothing |
| 5 | `C44` | class | `F` | X43 prints the literal prompt to send, and the allowlist and the isolation list side by side | `F` | nothing |
| 6 | `C39` | class | `F` | X37 prints `POST /key/generate` with the body naming `user_id` and `max_budget` | `F` | nothing |
| 7 | `C65` | class | `F` | X82 prints `GET /reports/` with the report id masked by the source, and names the fields returned | `F` | nothing |
| 8 | `C4` | class | `D` | X5 prints the SDK's guard and the two checks it skips; there is no request line | `D` | nothing |
| 9 | `C23` | class | `D` | X22, a mirror of a disclosed report: reuse described with screenshots, no request line | `D` | nothing |
| 10 | `C29` | class | `D` | X28, a mirror: the bypass described, no request line | `D` | nothing |
| 11 | `C43` | class | `D` | X41 describes the chain and prints no payload | `D` | nothing |
| 12 | `C58` | class | `D` | X59 is the option's own manual: it states the flag, the dependency and the deprecation, and prints no payload | `D` | nothing |
| 13 | `C6` | class | `P` | X10 has no request line; the row is a reading order over a signed assertion and a second copy | `P` | nothing |
| 14 | `C20` | class | `P` | X21 has no request line; the shape is a policy-reading procedure over a gadget set | `P` | nothing |
| 15 | `C41` | class | `P` | no source at all: the `Source` cell is `-`, and the shape says the identifier exists on the estate and no acceptor is known | `P` | nothing on the letter; a `P` row with no citation is a separate question, below |
| 16 | `3` | stack | `F` | S6 prints `GET https://<sap-commerce-server>/occ/v2/<base-site>/users/current/orders` and the `cache-control: public, max-age=120` response | `F` | nothing |
| 17 | `8` | stack | `F` | S14, the mirrored field report, prints `POST /authorizationserver/oauth/token HTTP/2`; S13, the CVE record, carries the fact and prints no request | `F` | nothing on the letter; see the mirror note |
| 18 | `6` | stack | `D` | S29 is the ASM API document: `POST /bind-cart` with its three query parameters and no evidence of abuse | `D` | nothing |
| 19 | `20` | stack | `D` | S22 is the CNA description inside the CVE record: no request line | `D` | nothing |
| 20 | `43` | stack | `D` | S50 is the WordPress handbook: every AJAX request goes to `wp-admin/admin-ajax.php`, with no payload for any action | `D` | nothing |

## Where a re-grade would actually land: the definition

The population, counted from the anchor keys' grades rather than from the `Source` cells:

| Letter | Rows | Anchored only on an `O` report | On `O` and `V` | Only on a `V` source | On our own run (`J`) | No anchor |
| --- | --- | --- | --- | --- | --- | --- |
| `F` | 39 | 29 | 2 | 8 | 0 | 0 |
| `D` | 66 | 27 | 4 | 31 | 2 | 2 |
| `P` | 48 | 0 | 0 | 0 | 0 | 48 |

The `D` sentence reads "rests on a vendor's own description or on a source the row itself says is second-hand". Read as
"the source is the vendor", it moves the eight `F` rows that are anchored only on a `V` source to `D`, and two of them
are in this sample (`C2` and `C44`) and both print a request or a payload a lane can send. Read as "the shape is
inferred from prose rather than printed", it leaves them where they are, which is what every row in this sample
supports. The estate applies the second reading and has never written it down. That sentence is the gap, and it costs
one clause to close.

## The mirror mark

`classes/PRIMITIVES.md` says an `M` after the date marks a source that is a mirror, and the class axis carries seven of
them. No stack row carries one, and stack row 8 is anchored on S14, which `sources/SOURCES.md` itself describes as
mirrored. So the convention is applied on one axis and not the other, and a reader of the stack files cannot tell a
mirrored shape from a printed one. The sample found this by reading the row, not by any check.

## What this does not establish

- Twenty rows of 153. The other 133 are unjudged, and this sample is not evidence that they would hold.
- Nothing about whether a lettered row is true, tested or useful - only that the letter matches what its source prints.
- Row 15 (`C41`) is a `P` row with no source. It is honest about what it is, and it is also the one row in the sample
  with nothing behind it. The owner ruled the same day that no row carries a bare dash, and the six rows that had one now
  name the reason in the cell instead; the marker is what a reader sees, and it is still a row with no public source.

## The clause, written

The owner adopted the second reading on 2026-12-09, the same morning, and it is now in two places: the `D` bullet in
`classes/PRIMITIVES.md` and the `D` row in `../README.md`. The sentence is that the line between `F` and `D` is where
the shape comes from, not who published the source: a vendor's own advisory or document that prints the request is `F`,
and `D` is where the shape is inferred from prose that describes a behaviour.

Re-read under that clause, the sample is 20 of 20 against a stated rule rather than by habit, and no row moved. The
population is unchanged: `F` 39, `D` 66, `P` 48. The eight `F` rows anchored only on a `V` source (`C2`, `C3`, `C14`,
`C44`, `C47`, `C48`, `C51`, `C64`) stay `F`, which is what the clause says they are.

## Two markers that came out of the sample

- The mirror mark now applies on both axes. Fifteen rows carry it, nine on the class axis and six on the stack axis
  (stack rows 1, 4, 5 and 29 on S2; rows 8 and 22 on S14; both keys are mirrors in `sources/SOURCES.md`), and no row
  cites a mirror without it.
- No row carries a bare dash. Six rows had one - `C41` and stack rows 40, 41, 23, 25 and 37, all `P` - and each now
  says in its `Source` cell that it has no public source, which estate pass raised it, and that nothing public states
  the shape.
