---
name: xpath-injection
description: Use when a lookup reads an XML document - a login against users.xml, a search over a catalogue held as XML, a config lookup - and a quote in the value changes which node the query selects.
triggers: [xpath, xml store, xpath injection, node selection, users.xml, catalogue xml]
class: [axis gap: injection; none in the axis; class-techniques.md C7 injection row]
owner: AT-06 class knowledge
used-by: api, web-front
feeds: [playbooks/xxe.md, playbooks/sqli-blind.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/api-contract-first.md]
---

# xpath-injection

No live route on this estate is confirmed for this class. The OCC surface is a REST API over a relational store and the
pharmacy host is WordPress on MySQL [I, `programmes/superdrug/SYSTEM-MAP.md` section 1, `_knowledge/wordpress/`]. The
candidate is any route whose backing data is an XML catalogue or configuration, which on a Hybris-shaped estate means
import and export tooling rather than the storefront. The class is worth having because the one verified case below is an
authentication bypass, not a search quirk.

## WHEN TO USE

- A lookup returns a record from an XML document: a login, a product lookup, a language or currency table.
- An error names XPath: `XPathExpressionException`, `Invalid XPath expression`, `Could not parse XPath`.
- A search accepts a value compared to an element's text, and a wildcard or a quote changes the result count.
- The application is Java and its data is XML, the common pairing for this class.

## THE PRIMITIVE

The application concatenates the value into an XPath expression:
`//user[username/text()='<input>' and password/text()='<input>']`. XPath has no parameter binding, and a quote closes the
literal. Two properties make it worse than it looks: a node-set in a boolean position is true when non-empty, so
`' or '1'='1` matches the first node in the document, and `count()` turns any expression into a number, which gives a
clean boolean oracle.

## THE REAL CASE

**CVE-2023-26261, UBIKA WAAP Gateway and Cloud through 6.10, CVSS 9.8**: "a blind XPath injection leads to an
authentication bypass by stealing the session of another connected user", fixed in 6.11.0 and 6.5.6-patch15. Read at
https://github.com/advisories/ghsa-37jf-hvwc-pj9p

The case fixes the shape of THE TEST in two ways. The injection was *blind*, so the read-out was a boolean rather than an
error page, which is why step 4 is a count oracle rather than an error probe. And the payout was a *session*, not a
record: the injection was used to reach another user's state, which is why step 3 tests the login path before any search
field.

## THE TEST

1. Baseline the lookup with a valid value and with a value that cannot exist. Record status, body and result count. That
   is the artifact.
2. Quote probe: `'` and `"` in the value. A parser error naming XPath is the lead; a normal empty result is the escaping
   working.
3. Boolean pair on the authentication path first, because that is where the case paid: `' or '1'='1` against
   `' or '1'='2`. The first returning a record the second does not is the class.
4. Count oracle, the reliable blind read-out: `' or count(//user)>0 or '1'='2` against
   `' or count(//user)>100000 or '1'='2`. A change between them proves the expression evaluates rather than being compared.
5. One-bit extraction only after step 3 or 4, using the measurement discipline in `playbooks/sqli-blind.md`.
6. Confirm on a second account you own, in a second session.

**Artifact the attempt carries.** The baseline pair, the confirming boolean pair with both bodies, and the exact request
line with its timestamp.

**Stop condition.** Stop at the first authentication that succeeds or the first node you should not read. Do not extract
the document: an XML user store is a credential store, and the finding is complete without its contents.

## THE CONTROL

- **A value compared literally.** A sibling field that treats `'` as a character and returns the same empty result proves
  the difference is the query, not the input handling.
- **The valid value still matches.** The legitimate lookup returns its record in the same session.
- **The count oracle on a known-true expression.** `count(//*)>0` is true for any document; if that does not change the
  answer, the value never reached an expression.

The edge gate is `playbooks/edge-vs-app.md` and is not restated.

## FALSE POSITIVES

- **An XML parse error, not an XPath error.** A malformed-document error means the parser broke before any query ran.
- **A quote returning zero results because the application escapes it.** The class's most common false positive.
- **A boolean difference caused by caching.** Buster, and a second session.
- **A result that came from SQL behind an XML view.** Read the error text to know which engine answered; if it is SQL, go
  to `playbooks/sqli.md`.
- **A WAF block on the quote.** Gate first.

## WHAT IT PAYS

Authentication bypass and read access to an XML data store, which in practice is a credential file or a catalogue with
internal pricing. The verified case paid as session theft, which is account takeover and ranks above a data read.

## BENCHMARK

Accepted:

- A boolean pair or a count oracle whose difference is reproducible, with both bodies and the timestamps.
- The login or the node reached, named by what it gave you: a session, a record outside your own.
- The XPath expression shape, demonstrated by an error that names the function or the attribute.
- The component and version where the target is a known product.

Rejected:

- A quote that produced an error, with no evaluation shown.
- A boolean difference that is the cache, or that disappears in a second session.
- Extraction of a credential file rather than one bit.
- A SQL error presented as XPath.
- A scanner result with no pair behind it.

## SOURCES

- [S1] https://github.com/advisories/ghsa-37jf-hvwc-pj9p - CVE-2023-26261, blind XPath to authentication bypass, the case
  this file is modelled on.
- [S2] https://owasp.org/www-project-web-security-testing-guide/v42/4-Web_Application_Security_Testing/07-Input_Validation_Testing/09-Testing_for_XPath_Injection/ - the quote probe, the `' or '1'='1` pair and the node-set truthiness.
- [I] No XPath-backed route identified on this estate (`programmes/superdrug/SYSTEM-MAP.md` section 1,
  `_knowledge/wordpress/`, read 2026-12-10).
