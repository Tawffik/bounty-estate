---
name: unicode-normalisation
description: Use when a filter and a sink disagree about what a string is - a blacklist that runs before normalisation, a path check before case folding, a length check before decomposition - and the question is what the sink receives after the library canonicalises.
triggers: [unicode, normalisation, normalization, nfkd, nfkc, fullwidth, homoglyph, case folding, path traversal, sanitize filename, cwe-180, canonicalisation]
class: [axis gap: bypass and chains; CWE-180 nearest]
owner: AT-06 class knowledge
used-by: web-front, api
feeds: [playbooks/upload-parser.md, playbooks/encoding-bypass.md, playbooks/path-traversal.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/api-contract-first.md]
---

# unicode-normalisation

## WHEN TO USE

- A sanitiser removes characters, then the framework or the filesystem normalises the result.
- A filename, a path, a username, an email address or a slug is filtered by one component and used by another.
- A blacklist rejects `/`, `..`, quotes or angle brackets, and the value then passes through a library that performs NFKD, NFKC, NFC or case folding.

## THE PRIMITIVE

A string has more than one representation, and canonicalisation is the step that maps one to another. Any filter that validates **before** the canonicalisation is validating a string that is not the one the sink will use. That is CWE-180, and it is the whole class: the order of operations, not the characters.

The artifact is one input that the filter accepted and that the sink received as something else - a path separator, a different case, a quote, a null. The proof is the effect at the sink, never the encoding: a payload that looks like a traversal is not a traversal until the file outside the directory is returned.

## THE REAL CASE

**CVE-2026-126604, CNA GitLab, published 2026-12-03, finder Alex Brumen (@brumens2), CWE-180, CVSS 3.1 7.4 High.** The record's description: "sanitize-filename (PyPI) < 1.2.1 is vulnerable to path traversal attacks. `sanitize()` removed blacklisted characters before applying Unicode NFKD normalization. Characters such as FULLWIDTH SOLIDUS (U+FF0F), FULLWIDTH REVERSE SOLIDUS (U+FF3C) and SMALL REVERSE SOLIDUS (U+FE68) passed the blacklist and became real path separators in the returned value. An attacker who controls the input filename could make `sanitize()` return an absolute path." The record carries its own worked input, `sanitize("\uFF0F..\uFF0F..\uFF0F..\uFF0Fetc\uFF0Fpasswd")`, and the fix is 1.2.1. Read at
https://cveawg.mitre.org/api/cve/CVE-2026-126604

Read it at the CNA record rather than at a mirror, because the value of the case is in the exact code points: three characters that a blacklist for `/` and `\` does not contain, and one NFKD pass that turns each of them into a separator. The library is a sanitiser; the bug is that it sanitised first and normalised second.

## THE TEST

1. Find the two steps and their order, from the library's own documentation or source: what the filter removes, and what the sink applies afterwards (NFKD, NFKC, NFC, NFD, case folding, percent decoding, a filesystem's own rules).
2. If the filter runs first, list the characters that normalise into your target character: fullwidth forms, small forms, combining marks, ligatures, and the compatibility characters that NFKD decomposes.
3. Send a benign instance of the normalised character through the chain and record what the sink does. Then send the pre-normalised form of the same character and record the same. The pair is the measurement.
4. Read the effect at the sink, not the response: the file path returned, the directory the write landed in, the account the value resolved to, the row the query matched.
5. Prove the smallest effect: a path outside the intended directory that you own, a read of one object you can name, a comparison that differs from the control.
6. Stop at the first effect. Do not enumerate, do not chain, and do not write outside a path you created.

**Artifact the attempt carries.** The two-step order with the source it was read from, the character pair (pre-normalised and normalised), and the sink's effect for each.

**Stop condition.** One input, one sink, one effect you can undo. No traversal beyond the first directory, no file written outside a path you created, and no second payload after the effect is visible.

## THE CONTROL

- **The normalised character itself**, sent through the same chain: if it is blocked, the filter works and the pre-normalised form is the bypass; if it is allowed, the sink does not care and there is no class here.
- **The same input against the fixed version** of the library, or against a build where normalisation runs first, which blocks both forms.
- **A library that documents canonicalisation before validation.** That is the fix, stated, and it closes the arm.
- **The sink's own answer for an ASCII traversal**, which should be a refusal; the pair of refusals is what makes the Unicode form's success meaningful.

## FALSE POSITIVES

- **A filter that normalises first.** Both forms are then caught, which is the control passing.
- **An input rejected at the sink for an unrelated reason** - length, a character class, an extension check - read as a bypass.
- **A response that echoes the normalised form without using it.** Rendering is not traversal; the effect is the proof.
- **Invalid UTF-8 or overlong sequences** rejected by the parser, which is a different class and a different finding.
- **A username that normalises into another user's name but is never compared after normalisation**, which is a display issue until a lookup uses it.
- **A payload that only works against your own test harness**, where your own code performed the normalisation the target's does not.

## WHAT IT PAYS

It pays where a sanitiser is a security boundary and the sink is the filesystem, a SQL query or an identity lookup: a filename that becomes an absolute path, a username that resolves to another account, a value that becomes a quote inside a query. The case above is High 7.4 with high complexity, which is the honest shape of this class - it needs a specific library order to exist at all.

The class is worth carrying on this estate because the estate's own platform normalises in several places at once (the application server, the filesystem, the database collation) and the estate's upload and traversal files both end at a sink that canonicalises.

## BENCHMARK

Accepted:

- The order of the two steps, with the library or the code that fixes it.
- The character pair and the sink's effect for each.
- The fixed-version control.
- The smallest undoable effect, named.

Rejected:

- "Fullwidth slash accepted by the filter", with no sink effect.
- A payload blocked at the sink and filed as a bypass.
- A rendered echo read as a traversal.
- A traversal beyond the first directory.
- A claim about the order with no documentation or source behind it.

## SOURCES

- [S1] https://cveawg.mitre.org/api/cve/CVE-2026-126604 - GitLab as CNA, published 2026-12-03, finder Alex Brumen: `sanitize-filename` before 1.2.1 removing blacklisted characters before NFKD, U+FF0F, U+FF3C and U+FE68 passing the blacklist and becoming separators, the worked input in the record, CWE-180, CVSS 3.1 7.4, fixed in 1.2.1.
