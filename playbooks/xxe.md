---
name: xxe
description: Use when a route accepts XML - a SOAP call, an SVG or document upload, an import, an xmlrpc endpoint - and the parser may resolve a DOCTYPE you supply.
triggers: [xxe, xml external entity, doctype, entity, soap, svg upload, xmlrpc, import]
class: [axis gap: injection; none in the axis; class-techniques.md C7 injection row]
owner: AT-06 class knowledge
used-by: api, web-front, clinics-booking
feeds: [playbooks/ssrf-cloud-metadata.md, playbooks/upload-parser.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/api-contract-first.md]
---

# xxe

This class has two verified cases against the product this estate actually runs, which makes it the strongest file in the
injection family. The candidates here, in the order worth checking: the OCC XML-accepting paths the two SAP records below
describe, the pharmacy host's `xmlrpc.php` if it answers, and any document upload where an SVG or a DOCX is parsed
server-side [I, `programmes/superdrug/SYSTEM-MAP.md` section 1, `_knowledge/wordpress/`, read 2026-12-10].

## WHEN TO USE

- A route takes XML, or a document that contains XML: SVG, DOCX, XLSX, RSS, SOAP, SAML, a sitemap upload.
- A form endpoint accepts a `Content-Type` change from `application/x-www-form-urlencoded` to `application/xml` without
  complaint.
- An error names a parser: `SAXParseException`, `DOCTYPE is disallowed`, `Premature end of file`, `XMLStreamException`.
- The application imports data from a partner: a feed, a catalogue, an order file.

## THE PRIMITIVE

A parser that resolves external entities fetches a URI named in the document and substitutes its contents. That gives file
read (`file:///etc/passwd`), SSRF (`http://169.254.169.254/...`) and, through a PHP wrapper, source disclosure. When the
value is not reflected, parameter entities and an external DTD turn the parser into an out-of-band channel.

## THE REAL CASE

Two, both SAP Commerce, which is the product this estate runs.

- **CVE-2020-6238**, SAP Commerce 6.6, 6.7, 1808, 1811 and 1905: the product "does not process XML input securely in the
  Rest API from Servlet xyformsweb", CWE-611, affecting confidentiality and availability. Read at
  https://nvd.nist.gov/vuln/detail/cve-2020-6238
- **CVE-2018-2463**, SAP Hybris Commerce 6.*: "The Omni Commerce Connect API (OCC) of SAP Hybris Commerce ... is
  vulnerable to server-side request forgery (SSRF) attacks. This is due to a misconfiguration of XML parser that is used
  in the server-side implementation of OCC." Read at https://cveawg.mitre.org/api/cve/CVE-2018-2463

The pair is worth more than either alone. The first names a servlet, so the request surface is a path rather than a guess.
The second says the same misconfiguration reaches through OCC, which is the API this programme works, and it shows the
class paying out as SSRF rather than as file read. THE TEST's steps 1 and 6 exist because of these two: a servlet that
takes XML is the first candidate, and the SSRF arm is not a bonus, it is the arm that worked on this product.

## THE TEST

1. Baseline the route with a valid XML body, and with the same body sent as JSON, recording status and body. The JSON arm
   tells you whether XML is genuinely parsed or only accepted.
2. Benign entity first, always: `<!DOCTYPE foo [<!ENTITY xxe "PROBE">]>` with `&xxe;` in a field the response reflects. If
   `PROBE` appears, entities are processed and the class is live. If the document is rejected outright, write the negative
   and stop.
3. In-band file read: the same document with `<!ENTITY xxe SYSTEM "file:///etc/passwd">`, and the Windows twin, in a field
   the response reflects.
4. Error-based read where nothing reflects: an entity pointing at a nonexistent file, so the parser's own error names the
   path it tried.
5. Out-of-band: a parameter entity pointing at a file, plus an external DTD on a host you control, with the parameter
   entity substituted into a URL. `xxeserv` or `interactsh-client` provides the listener [I,
   `_shared/INSTALL-webapp.md`].
6. SSRF arm, which is the arm CVE-2018-2463 proves on this product: an entity pointing at an internal address, and the
   stop rules for that arm are owned by `playbooks/ssrf-cloud-metadata.md`, not restated here.
7. Content-type arm: the same document with `Content-Type: application/xml` on a route that normally takes a form body.

**Artifact the attempt carries.** The benign-entity response showing `PROBE`, and one file read or one OAST callback with
its timestamp and the exact request.

**Stop condition.** One file is the proof. Read `/etc/hostname` or the Windows twin, never `/etc/shadow`, never a
configuration file with credentials, and never the cloud metadata credential path. No billion-laughs, ever: it is a denial
of service against a live host.

## THE CONTROL

- **The benign entity.** `&xxe;` rendering `PROBE` is the positive answer that entities are resolved. Without it a failed
  file read proves nothing.
- **A JSON body on the same route.** If JSON is accepted and XML is parsed, the pair shows which parser is in the path.
- **A DTD that is refused.** `DOCTYPE is disallowed` is a real negative with a real control, and it is worth writing down.

The edge gate is `playbooks/edge-vs-app.md` and is not restated.

## FALSE POSITIVES

- **The entity echoed but not resolved.** The response contains `&xxe;` as text. Check the exact bytes.
- **A file read from your own upload.** The content is the document you sent, not the host's file.
- **A parser that resolves internal entities only.** The benign probe succeeds and the `SYSTEM` read fails: a negative, not
  a partial finding.
- **A WAF that rejects the DOCTYPE.** Gate first, then `playbooks/bypass-encoding-and-filters.md`.
- **A callback from the upload scanner rather than the parser.** Attribute it by identifier and source address.

## WHAT IT PAYS

File read on the application host, SSRF into the internal network, and on a Java stack a path to RCE through a wrapper or a
deserialisation gadget. On this estate the two SAP records show both payout shapes on the same product: one read the
filesystem through a servlet, the other reached internal services through OCC.

## BENCHMARK

Accepted:

- The benign entity rendering its value, beside the same document with the entity removed.
- One file whose content you could not otherwise read, or one callback carrying your identifier, with the request.
- The component named: which servlet, which API, which upload handler parsed the document.
- The parser's configuration stated where it decides the outcome (external entities on, DTD allowed).

Rejected:

- A `SYSTEM` entity that produced an error, with no benign-entity probe to show entities work at all.
- A file read of a file you uploaded yourself.
- A callback that cannot be attributed to the target's parser.
- Billion-laughs or any resource-exhaustion payload as the proof.
- A "possible XXE" from a scanner with no document and no response.

## SOURCES

- [S1] https://portswigger.net/web-security/xxe - the file-read and SSRF arms, the content-type arm in step 7, and the
  XInclude note for parsers that ignore a DOCTYPE.
- [S2] https://portswigger.net/web-security/xxe/blind - the parameter-entity and external-DTD arm in step 5, and the
  error-based read in step 4.
- [S3] https://nvd.nist.gov/vuln/detail/cve-2020-6238 - CVE-2020-6238, SAP Commerce xyformsweb servlet, CWE-611.
- [S4] https://cveawg.mitre.org/api/cve/CVE-2018-2463 - CVE-2018-2463, OCC SSRF through a misconfigured XML parser.
- [I] `_shared/INSTALL-webapp.md` - `xxeserv` and `interactsh-client` installed, so the out-of-band arm needs no new
  tooling.
