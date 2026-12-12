# Cross-site scripting - the request that worked, the test that closes it, and what the record shows

One class, three places a value can end up: inside the page's own data blocks, inside a document the application serves
back, and inside a template that renders it. The class is the same question at each - does the value leave the data
context it was written into - and the answer differs per place, which is why a scanner's reflected-string finding is not
this file's first test. Read this before the first request on any route that echoes a value, and read `UPLOAD.md` beside
it for the file that is served back as a document. The technique rows are `C66` on the class axis, with `C56` for the
template case and `C59` for the console that a script would reach.

**Ids here are local to this file** (`XSS-1` onwards) and do not consume the class-axis `C` space. One row is our own run
and says how far it got; two are quoted from stored captures, and `Tested against` stays blank on those until a lane
measures one.

## 1. The falsifier: what closes XSS on a route

Protection is per place and per context, and an application that protects every place but one is still vulnerable
(`S102`). That sentence is the whole falsifier, and it turns the class into three questions a lane answers before it
sends anything:

1. **Where does the value land?** A text node, an attribute, an inline script, a JSON block, a header. The block is the
   one this estate keeps missing: a term inside `application/ld+json` or an app-state blob is data until the block's own
   syntax is closed, and then it is script.
2. **Is the value encoded for that place, or is it filtered?** A strip that removes `<` and `>` is removal, not encoding,
   and it says nothing about the other contexts the same value reaches (`C66`, `XSS-1`).
3. **Does the browser execute it?** The test is the rendered document's own behaviour, not the presence of the string in
   the response. A reflected value that comes back as text closes the route for this class.

**What closes it:** a payload that leaves the data context and executes, shown in the browser, with the same request
carrying a benign value as the control and the response showing where the value landed. Anything less is `unmeasured`:
a string in a response is not execution, and the estate's own contract refuses a finding whose control is missing
(`_knowledge/CONTRACT.md` section 8).

**What closes the browser half of an upload:** the response's own `Content-Type` and its sanitisation. A text file served
as `text/html` executes, and the upload was only the carrier (`UPL-2`, `XSS-3`).

### Three families: where the value travels, how the browser re-reads it, and how many times it is decoded

The three questions above say what to look for. These three families say what to vary. Each names the variation and
the observation that separates an open route from a closed one, and none of them is a payload list: the variation is
a source, a framing character or a decoding layer, and the observation is what the browser's own tree contains
afterwards.

| Id | Family | How to vary the input | What separates the two cases | Shape | Provenance | Source |
| --- | --- | --- | --- | --- | --- | --- |
| XSS-F1 | The DOM source-to-sink path | Find where a value enters the browser without the server seeing it - the URL fragment, the query string read by a script, `document.referrer`, a `postMessage` handler, a storage key, a fetched JSON field - then find which DOM API it reaches: `innerHTML`, `insertAdjacentHTML`, `document.write`, an `eval`-shaped call, a `src` or `href` assignment, a library's `html()` helper. Vary the source and watch the sink, not the response | The server's answer is identical in both cases, so the response body is not the evidence. Execution in the sink is the finding, shown in the browser with the same page and a benign value as the control; a sink that receives the value as text - `textContent`, an attribute set through the property - closes it. A source that never reaches any sink closes the route for this class, and the note says which source was traced and where it stopped. The sink is also the fix the source prescribes, which is why the family is a path and not a string | The sink is the fix the source prescribes, and the four subcontexts a script context reaches are the map to walk: [A: S109 "The best way to fix DOM based cross-site scripting is to use the right output method (sink)." captures/s109-owasp-dom-xss-prevention.md] [A: S109 "In JavaScript code, the main context is JavaScript but with the right tags and context closing characters, an attacker can try to attack the other 4 contexts using equivalent JavaScript DOM methods." captures/s109-owasp-dom-xss-prevention.md] | D | S109 V fetched 2026-12-09 |
| XSS-F2 | Parser differential and mutation | Hold the value that survived the filter and change the framing instead: a non-alpha-non-digit where the filter expects whitespace after a tag name, a namespace switch into SVG or MathML, a comment or CDATA context, a rawtext element such as `textarea`, `title`, `style` or `script`. Then round-trip it: write the sanitised output into the live document and read the tree back, because a sanitiser works on a string and the browser re-parses what it is given | The differential is open when the browser's tree holds a script-bearing node that the filter's model did not contain for the same bytes, and closed when both agree. Mutation is open when the sanitised string is inert and the same string is executable after being written into the live document and re-read, and closed when the re-parsed tree carries no executable node. The control is the same input through the same sanitiser, read back as a tree rather than compared as a string, because two parsers disagreeing is the whole family | Two parsers disagreeing is the family, and the sanitiser's own statement is that the tree, not the string, is what matters: [A: S110 "The Firefox HTML parser assumes a non-alpha-non-digit is not valid after an HTML keyword and therefore considers it to be a whitespace or non-valid token after an HTML tag. The problem is that some XSS filters assume that the tag they are looking for is broken up by whitespace." captures/s110-owasp-xss-filter-evasion.md] [A: S111 "mutation XSS, namespace confusion, DOM clobbering, rawtext breakouts, and more" captures/s111-dompurify-readme.md] [A: S111 "DOMPurify cannot undo engine mutations that already fired _before_ `sanitize()` was called (a patch applied on connection, a `selectedcontent` re-clone, and so on)." captures/s111-dompurify-readme.md] | D | S110 V fetched 2026-12-09, S111 V fetched 2026-12-09 |
| XSS-F3 | The normalisation layers | Send a canary that only becomes the term after one specific decoding step, and stack the layers the stack applies: an HTML character reference with leading padding and no semicolon, a percent-encoded value decoded once by the server and again by a script, a JavaScript escape in a string that is later evaluated, a fullwidth or overlong form, and the transfer encoding the edge may re-read. One layer at a time, then the pairs | Open when the filter inspected one form and the browser executed a different one: the canary arrives at the sink decoded into the term while the filter's own output shows the encoded form it let through. Closed when the term is neutralised at the last layer before the sink, which is the only layer that counts. The number of decoding steps is the finding's content, so the report carries both forms - what was sent and what the browser held - because a strip that holds at one layer says nothing about the next | The layer count is the finding, so both forms go in the report: [A: S110 "since most people don't know about padding - which can be used up to 7 numeric characters total." captures/s110-owasp-xss-filter-evasion.md] [A: S109 "The complication is compounded by the differing meanings and treatment of encoded values within each subcontext (HTML, HTML attribute, URL, and CSS) within the execution context." captures/s109-owasp-dom-xss-prevention.md] | D | S110 V fetched 2026-12-09, S109 V fetched 2026-12-09 |

## 2. The requests that worked

| ID | Primitive | Class | Precondition it needs | Shape, where the source gives one | Provenance | Source | Tested against | Result |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| XSS-1 | A search term is rendered into the page's own JSON-LD block and its app-state blob, and the filter on it removes the characters it can name instead of encoding the value for the context it lands in | xss / storefront rendering | A search or filter page whose term comes back inside a machine-readable block as well as in the visible text, where one parameter carries the term and a neighbouring parameter changes the render. Visible from outside: the control term appears twice, once where a reader sees it and once inside the block | Our own run: the control `GET /search?query=zqx9ctl` answered 200 with the marker in both `#json-ld` and `#spartacus-app-state`, `sort`, `text` and `searchTerm` were byte-identical to the control while `currentPage` and `pageSize` changed the render, and the strip held under four evasions - double-encoding, fullwidth, a null byte and a newline - with both brackets removed each time. [A: X88 "`/search?query=zqx9ctl&currentPage=zqx9ctl`" captures/x88-superdrug-xss-blocka-2026-12-09.md] [A: X88 "`zqx9%00%3Cb%3Em4`" captures/x88-superdrug-xss-blocka-2026-12-09.md] [A: S102 "When a server template inserts string data into an inline script, use an encoder documented for both the JavaScript string and the enclosing HTML script." captures/s102-owasp-xss-context-encoding.md] The oracle is the block's parse, not the page's text: a payload row returning 200 with the block's own syntax intact changes what the page's JSON-LD reader reports. Every row carrying block-breaking syntax answered 403 at the edge, so the payload rows are UNMEASURED(edge) and no breakout was observed | D | X88 J 2026-12-09, our own run: it measured the strip and the two live parameters and left the payload rows at the edge, and its own provenance block records `primitive: NONE`, calling its rows inventory the binder refuses as findings. S102 V fetched 2026-12-09, the rule the falsifier rests on; it prints no payload | superdrug www.superdrug.com, 2026-12-09 (transport T1, no User-Agent) | Control 200, marker in both blocks, the strip held under four evasions, and every payload-shaped row answered 403. No breakout was observed and nothing was executed |
| XSS-2 | A documentation page renders values an unauthenticated caller supplies, and the product ships it beside the application it documents | xss / documentation surface | A vendor product whose API console or reference page is deployed on the same estate, reachable without a session, and renders a value from the request or from a stored source | No request is printed by the source. The record names the surface and the missing control: [A: S28 "Due to insufficient input validation, SAP Commerce (Swagger UI) allows an unauthenticated attacker to inject the malicious code from remote sources" captures/cve-2025-27434-cveorg.md], with CWE-79 as the classification and user interaction required. The request is the console's own page with the value in the parameter the record names; the control is the same page with a benign value, which must render as text | D | S28 V 2025-03-11 - the record states the class and the missing control and prints no request, so the row is a surface to test and not a request to send | - | - |
| XSS-3 | An uploaded file is served back as a complete HTML document with no sanitisation, so the upload carries the script and the render route executes it | xss / stored through upload | A route that serves whatever was stored, returning a document content type for a text upload, on the same origin as a session worth taking | The stored half of the published case: [A: X56 "By uploading a `.txt` file containing HTML tags and malicious scripts, the link generated by the system confirmed code execution in the client context." captures/x56-katrinasec-ssti.md] [A: X56 "POST https://site.target.com/mtt/public/acc/teste/s/base/uploadResource" captures/x56-katrinasec-ssti.md] The control is the same body fetched as an attachment or with a text content type, which must not execute. The upload side of the same case is `UPL-2` | F | X56 O 2026-04-25 | - | - |

## 3. What separated the paid report from the unpaid ones

**This class has no aggregate in the register.** `X65` to `X73` carry a disclosed and paid count for nine classes and
XSS is not one of them, so this file quotes no ratio and does not borrow another class's. The class is paid as the
impact at the end of the chain rather than as the string: `XSS-3` paid as a chain to RCE, and the storefront's own
session material is what makes `XSS-1` worth a lane's day - the access token is persisted in browser storage, not in an
`httpOnly` cookie (`S31`), so a single execution on that origin is a session.

**What the paid ones had.** The place the value landed, printed from the response; the benign control through the same
route; and the impact named - a token read out of storage, an action taken as the victim, a file served to someone else.
`XSS-2` is the strongest form of that in the estate because the surface needs no session at all.

**What the unpaid ones look like.** A reflected string with no execution, a payload that answered 403 at the edge and was
written up as blocked, and a strip of `<` and `>` reported as sanitisation. Each is a report on a precondition nobody
established, which is the shape `_knowledge/from-finding-to-paid/TRIAGE.md` section 7 records being closed on
significance.

**What the sources do not settle.** `XSS-1` is our own run and it measured a strip, not a breakout. `XSS-2` is a CVE
record, which states the class and the missing control and prints no request. `XSS-3` is one organisation's writeup of a
live engagement. No capture pairs a paid XSS with an N/A on the same route.

## 4. Reach on a stack we have already mapped (rule 71)

| Where the value lands | Rows on our stacks that reach it | The first request on a mapped target | What the answer tells you |
| --- | --- | --- | --- |
| A storefront's own data blocks | superdrug, `C66` and `XSS-1`; spartacus 26 (the token in browser storage, which is what a script on that origin would take, `S31`) | The control term in the search parameter, then the same term in a page-size parameter to show the block is rendered rather than echoed | The term in two carriers and a live neighbouring parameter is the block being built; a strip of the brackets closes the route for this class and says nothing about encoding elsewhere |
| A documentation or console page | hybris-platform 19 (script in the Swagger UI page), `S28` and `XSS-2` | The console's own page with the parameter the record names, unauthenticated, then the benign control | A page that renders the value as markup is the finding; a page that escapes it closes the surface |
| A file the application serves back | wordpress 52 (upload whose type and path the caller decides), `UPL-2` and `XSS-3` | Upload a text file whose body is HTML, then fetch the path the response named and read its content type | A document content type on a text upload is the browser half of the class; an attachment header closes it |

## 5. What this file does not hold

- **No execution observed on any target of ours.** `XSS-1` measured a strip under four evasions and every payload-shaped
  row answered 403 at the edge. Nothing in this file was executed anywhere, and the row says `UNMEASURED(edge)` rather
  than naming a class it did not measure.
- **No stored XSS measured.** `XSS-3` is a writeup; no route of ours has served a file back as a document.
- **The token reach is a reading, not a theft.** `S31` documents that the storefront persists its access token in browser
  storage; nobody in this estate has taken one.
- **No family worked yet.** `XSS-F1` to `XSS-F3` are method, not measurement: each names what to vary and which
  observation separates the two cases, and no lane has run one, so none carries a `Tested against` or a `Result`.
- **No aggregate.** The register carries no XSS class page, and the file says so rather than quoting another class's.
- **The template case is not here.** A value evaluated by a template engine is `C56`, and it is `INJ-1` and `INJ-2` in
  `INJECTION-FAMILY.md`; this file does not repeat it.

<!-- knowledge-class-axis:begin - generated by scripts/knowledge-class-axis.py from _knowledge/classes/PRIMITIVES.md; do not edit -->
## 6. The class-axis rows for this family

The axis holds 1 row for this class. Generated from `_knowledge/classes/PRIMITIVES.md` so a lane
does not have to know the axis to find them; the sections above teach how to work them, and each
row's own `Tested against` cell says what has been measured on it.

- `C66` - xss / storefront rendering - A search term is rendered into the page's own JSON-LD block, and the filter on it removes the characters it can name instead of encoding the value for the context it lands in

<!-- knowledge-class-axis:end -->
