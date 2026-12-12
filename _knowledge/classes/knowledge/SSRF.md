# SSRF - the request that worked, the test that closes it, and what the paid report had

Read this before the first request on a target that fetches a URL for a user: an importer, a preview, a webhook tester, a
PDF renderer, a monitoring check, a migration field. It holds the falsifier that closes server-side request forgery, the
requests that took results in published work, the difference between the report that paid and the one that closed unpaid
in the same class, and where the class sits on a stack this estate has already mapped (rule 71). The technique row is
`C46` and `C61` on the class axis; this file is the request, the oracle and the verdict.

**Ids here are local to this file** (`SSRF-1` onwards) and do not consume the class-axis `C` space. Nothing here was sent
to a target: every Shape cell is quoted from a stored capture, and `Tested against` stays blank until a lane measures one.

## 1. The falsifier: what closes SSRF on a parameter

Four tests, in this order, because each one is cheaper than the next and any of them can end the parameter:

1. **There is a fetcher at all.** Point the parameter at a listener you control and confirm the request arrives. No
   callback means no server-side fetch, or egress you cannot see; that is `unmeasured`, not closed, and it is the most
   common wrong close in this class.
2. **The destination is not the string.** Ask for the same internal address three ways: by name, by address and in a
   second encoding. A check that refuses `localhost` and accepts `169.254.169.254` is a name check, not a destination
   check, and that asymmetry is the finding (`SSRF-4`, which is our own run).
3. **The response comes back.** A callback proves the fetch; only a body, a timing difference or a validation oracle
   proves the read. Where the body is not returned, the oracle in `SSRF-2` is the published way to read it back one
   character at a time.
4. **The impact is the credential, not the reach.** An internal 200 on a health endpoint is a medium nobody pays for; the
   metadata credential that follows it is the report.

**What closes it:** a parameter that produces no callback from a listener the lane controls, or one where every internal
destination - name, address, and both encodings - is refused by the same uniform answer while an external address is
fetched normally. A refusal that varies with the encoding closes nothing: it measures the check, not the fetcher.

## 2. The requests that worked

| ID | Primitive | Class | Precondition it needs | Shape, where the source gives one | Provenance | Source | Tested against | Result |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| SSRF-1 | A redirect parameter is followed server-side, so the fetcher reaches whatever the redirect names | ssrf / open redirect chain | A URL parameter the server fetches, and a fetcher that follows redirects without re-checking the destination. The published chain reached IMDS through a PDF service that fetched the same parameter | The metadata host answers through the parameter: [A: X74 "curl \"https://api.target.com/v2/redirect?url=http://169.254.169.254/latest/meta-data/iam/security-credentials/\"" captures/x74-ssrf-open-redirect-imds.md] and the role name comes back. The control is the same call with an address that cannot answer, which returns the fetcher's error instead The same shape on an import feature, from a blog rather than a vendor advisory or a bounty report, so it grounds the shape and not a live target: [A: X122 "POST /api/profile/import-avatar HTTP/1.1" captures/packetwanderer-ssrf-import-by-url.md] carries the caller's URL in a JSON body, and the same page walks that route through a 302 to loopback with [A: X122 "POST /api/media/import" captures/packetwanderer-ssrf-import-by-url.md] | F | X74 O (undated page, disclosure 2025-10) | - | - |
| SSRF-2 | A monitoring check is a fetcher: host, path and custom headers are caller-chosen, and response validation reads the body back | ssrf / uptime check | A product that lets a user define an outbound check with a hostname, a path and headers, plus a response-validation feature that reports whether the body contains a string | The check is configured as [A: X64 "Protocol: HTTPHostname: 169.254.169.254Path: /computeMetadata/v1/project/project-idCustom Headers: Metadata-Flavor: Google (required for /v1/ metadata endpoints)" captures/x64-google-cloud-monitoring-ssrf.md] and the body is then read out with a validation rule that asks whether the response contains a guessed string. The report states the mechanism: [A: X64 "Response validation is a feature that checks if the response body contains a specific string." captures/x64-google-cloud-monitoring-ssrf.md] The oracle is the whole finding: the body is never returned, only compared | D | X64 O 2020-11-12 | - | - |
| SSRF-3 | The fetch tool takes its URL from the model, and follows redirects without re-checking the destination | ssrf / agent tool | An agent host running a fetch tool that validates the scheme and not the destination, where prompt injection in a page or document can aim the tool | The call is printed, against a live metadata endpoint rather than a stand-in: [A: X121 "--- calling fetch('http://169.254.169.254/latest/meta-data/iam/security-credentials/mcp-scan-ssrf-test-role/') ---" captures/mcp-witness-fetch-ssrf.md] returned a credential triplet in the tool's response body. What the issue and the CVE fix as the behaviour: [A: X46 "followed redirects without re-checking the destination" captures/x46-mcp-fetch-ssrf.md] The fix's own notes name a DNS-rebinding window between check and connect, so the class survives the patch in a narrower form | D | X121 O (fetched 2026-12-10), X46 V 2026-10-02 | - | - |
| SSRF-4 | A managed service dials the host the caller names, and the check is on the name rather than the address | ssrf / managed data service | A service-creation parameter that takes a source host, reachable from the outside because it is in the documented configuration | The parameter is documented as a host the caller supplies - [A: X61 "Hostname or IP address of the server where to migrate data from" captures/x61-aiven-valkey-advanced-params.md] - and the create call is printed in the run's own script, which sends POST to /v1/project/<project>/service with a JSON body carrying user_config.migration.host: [A: X63 "POST /v1/project/$PROJECT/service with migration.host=169.254.169.254:80" captures/x63-aiven-valkey-migration-host-run.md] The result beside that call: refused for a name - [A: X63 "Invalid input for migration.host: Invalid hostname: localhost is not allowed" captures/x63-aiven-valkey-migration-host-run.md] - and accepted and dialled for the link-local address - [A: X63 "create_status=200 project=bugcrowdninja-b0e3-b plan=free-1 cloud=do-sfo host=169.254.169.254 port=80" captures/x63-aiven-valkey-migration-host-run.md] The asymmetry between those two lines is the finding | D | X63 J 2026-12-07, X61 V living doc | - | - |

## 3. What separated the paid report from the unpaid ones

**The class pays less often than its reputation.** Of the disclosed reports that carry this class, a minority show a
public bounty: `X67` records 2,011 disclosed reports carrying it and 127 with a public bounty - and a disclosed report with no public award is
not the same thing as an N/A, so read that as a ceiling on the paid share rather than a verdict on any one report.

**What the paid ones had.** In `SSRF-1` the money followed the metadata credential and a role that could read a bucket;
in `SSRF-2` it followed a body read out through a validation oracle, at $31,337, and the researcher had to build that
oracle because the product did not return the body. Both are the third test in section 1: a reach that produced a
credential or a body, not a reach that produced a 200.

**What the unpaid ones had in common, as far as the sources show.** `X64` states that most of the usual SSRF targets were
blocked and only the metadata host answered. A report written on the blocked destination would have been a report on the
filter, which is the shape that closes: it describes the product's defence rather than a read. That is the discriminator
this class turns on, and it is also why the falsifier in section 1 refuses to close on a single refused address.

**What the sources do not settle.** None of the captures pairs a paid and an unpaid report on the same programme and the
same parameter, so the separations above are read across reports rather than within one programme. Said plainly because
it matters: the aggregate is evidence about frequency, and the two cases are evidence about what the report contained,
not about how a triager ruled.

## 4. Reach on a stack we have already mapped (rule 71)

| Where the fetch lives | Rows on our stacks that reach it | The first request on a mapped target | What the answer tells you | Tested against |
| --- | --- | --- | --- | --- |
| A platform parameter that makes the server fetch a URL | hybris-occ 41 (make the platform fetch a URL you choose) | The parameter with a listener you control, then the same parameter with the metadata address | The listener hit is the fetcher; the metadata answer without a listener hit means something else fetched, and the claim is not yours | - |
| An XML body the parser resolves entities in | hybris-platform 37 (parse an external entity out of an XML body) | A body with a parameter entity pointing at your listener | A hit is the same class by another door, and the falsifier is the same: the destination, not the string | - |
| A managed service whose create call takes a source host | our own run on the data service (`SSRF-4`), aiven's documented `migration.host` | The create call with a hostname you control, then with the link-local address, then with the address in a second encoding | The pair of answers names the check: uniform refusal closes it, a difference between name and address opens it | aiven api.aiven.io, 2026-12-07: proven - `user_config.migration.host` refuses `127.0.0.1` and four obfuscations of it by string comparison, accepts `169.254.169.254`, and the migration client dialled it and handed back the target's first line (`Protocol Error: b'HTTP/1.1 400 Bad Request'`); the `127.0.0.1` control answered `Can't connect to the migration source`. `PROOF.json` verdict `proven-clean`, 180.3 s, service deleted. No listener was placed, so the claim is a responder at the link-local address and not a host we control, and the second encoding named in this row was not run. (2026-12-07-valkey-migration-host.md) |

## 5. What this file does not hold

- **No request for `SSRF-3`.** The issue and the CVE describe the behaviour and the reproduction, and the capture prints
  no call. The row says so instead of inventing one.
- **No blind-SSRF row.** The estate holds no capture of a blind SSRF writeup, so the timing-oracle shape is a named gap
  rather than a row with a borrowed anchor.
- **One of three rows measured.** The managed-service row is the aiven run at `C61` (2026-12-07): the field refused `127.0.0.1`
  and four obfuscations of it by string, accepted `169.254.169.254`, and the client dialled it and returned the target's first
  line, with `PROOF.json` at `proven-clean`. No listener was placed, so the destination is named and the attribution is not ours.
  The fetch-parameter row still needs a listener and the XML-entity row needs a body the parser resolves; neither has been run.

<!-- knowledge-class-axis:begin - generated by scripts/knowledge-class-axis.py from _knowledge/classes/PRIMITIVES.md; do not edit -->
## 6. The class-axis rows for this family

The axis holds 2 rows for this class. Generated from `_knowledge/classes/PRIMITIVES.md` so a lane
does not have to know the axis to find them; the sections above teach how to work them, and each
row's own `Tested against` cell says what has been measured on it.

- `C46` - ssrf / agent tool - The fetch or browse tool takes its URL from the model and the network path is not filtered
- `C61` - ssrf / managed data service - A managed service dials a host the caller names, and its blocklist is a name check rather than an address-class check

<!-- knowledge-class-axis:end -->
