# STRUCTURE.md - which published corpus a class entry should look like, and what our four fields keep

Compiled 2026-12-10. This is a structure note, not a class file: it holds no class row and no shape. It answers one
question the owner asked - a class entry that is a paragraph of theory is useless, so what should an entry be, and does
any published corpus already do it better than the four fields we gave it (`TEST`, `INPUT`, `SIGNAL`, `LINK`).

**Method.** Six corpora read directly, one page each, on 2026-12-10. For each: what one entry is, what fields the
structure forces, what it links to, and how a reader can tell a confirmed entry from a described one. Pages read:

- `https://attack.mitre.org/techniques/T1190/`
- `https://owasp.org/www-project-web-security-testing-guide/v42/4-Web_Application_Security_Testing/05-Authorization_Testing/04-Testing_for_Insecure_Direct_Object_References` (the `/latest/` path for the same page renders an empty shell, so v42 is what was read)
- `https://portswigger.net/web-security/access-control/idor` and `https://portswigger.net/web-security/access-control/lab-insecure-direct-object-references`
- `https://book.hacktricks.wiki/en/pentesting-web/web-vulnerabilities-methodology.html`
- `https://github.com/swisskyrepo/PayloadsAllTheThings`
- `https://raw.githubusercontent.com/jhaddix/tbhm/master/README.md`
- `https://api.github.com/advisories/GHSA-2f4c-vrjq-rcgv` and `https://github.com/CVEProject/cve-schema`

**Not read: PTES.** `pentest-standard.org` answered HTTP 000 on two attempts, an archive copy returned an empty shell,
and the mirror tried was a page shell. PTES is therefore not evidence here and nothing is taken from it. What is known
of its phase order comes second-hand through TBHM, which follows it.

## 1. MITRE ATT&CK, T1190

Unit: a technique, with sub-techniques as children. Fields it forces: id, name, the tactics it belongs to, platforms,
contributors, version, created and modified dates, description, Procedure Examples, Mitigations, Detection Strategy,
References. Links: tactics (its classification axis), groups and software in the procedure examples, mitigation ids,
CVEs. How a reader knows an entry is confirmed: the Procedure Example, a named group doing a named thing, carrying a
CVE. A technique with no procedure example is described, not observed, and the page shows that by leaving the section
short rather than filling it. It has no "how to test" and no expected result: the entry is typed by what it is for.

## 2. OWASP WSTG v42, WSTG-ATHZ-04

Unit: a numbered test inside a category. Fields it forces: the id, Summary, Test Objectives, How to Test (sub-cases as
headings, each a scenario with its own steps), References. Links: the category index, the references, related tests.
How a reader knows an entry is confirmed: they do not. There is no expected-result field and no lab; the page tells you
how to test and stops. That is the largest gap among the six, and the reason our `SIGNAL` field is worth more than
WSTG's shape rather than less.

## 3. PortSwigger Web Security Academy, IDOR

Unit: a concept page, with labs as separate pages. Fields: what it is, why it happens, examples by context (records,
file paths, URLs), how to find it with Burp, and a list of labs. Links: concept to labs, lab to its goal and solution.
How a reader knows an entry is confirmed: the lab. The page does not assert that something is a bug; it points at a
place where the bug demonstrably is, with a stated goal and a solution. Of the six this is the strongest confirmation
device: an entry is confirmed when there is somewhere it can be run and shown.

## 4. HackTricks methodology page, and PayloadsAllTheThings

HackTricks unit: a checklist line, class plus component plus link, grouped by phase. PayloadsAllTheThings unit: a
payload block per technique, findable by vulnerability name from a table of contents and copyable as is. Fields
forced: a name, and payloads or steps. Links: dense internal links, which is the whole navigation model. How a reader
knows an entry is confirmed: they cannot. Neither carries a date, a target, a source or an outcome. These two are the
counter-example worth naming: the largest and most used corpora on the list, and neither can tell a reader whether
anything in it ever worked.

## 5. CVE record and GHSA advisory

Unit: one vulnerability, one id. Fields the advisory JSON forces: `ghsa_id`, `cve_id`, `identifiers`, `summary`,
`description`, `severity`, `cvss` and `cvss_severities`, `cwes`, `vulnerabilities` (package plus affected and patched
ranges), `references`, `published_at`, `updated_at`, `withdrawn_at`, `source_code_location`, `epss`, `credits`. Links:
the CVE, the package and version ranges, CWE, references. How a reader knows an entry is confirmed: the affected and
patched ranges, and the record's own state, published or withdrawn. This is the right model for the source register,
which already looks like it. It is not a model for a class entry.

## 6. The recommendation

Keep `TEST`, `INPUT`, `SIGNAL`, `LINK` as the operative layer. None of the six carries a per-entry test, input and
signal triple; WSTG comes closest and stops at how to test, with no expected result and no lab. The published
structures do not beat the four fields on executability, and none of them is copied wholesale.

Three things are taken, all additive, one block per entry in section 7 of a class file:

- **`OBJECTIVE`** from WSTG's Test Objectives: one sentence, what the test must establish, so a lane knows what it is
  for before it reads the steps.
- **`CONFIRMED BY`** from PortSwigger's lab: the row's own `Tested against` cell, or `none`. A block whose value is
  `none` is described rather than confirmed, and that is now visible on the page instead of implied.
- **`SOURCE`** from ATT&CK's procedure examples and GHSA's references: the `X` or `S` register row the shape rests on,
  the way a procedure example names its CVE.

`LINK` keeps its meaning: the entry this one leads to when confirmed and when refuted.

## 7. What the 17 blocks say today

| class file | blocks | `CONFIRMED BY: none` | measured negative | confirmed with a run |
| --- | --- | --- | --- | --- |
| `classes/knowledge/IDOR-ADMIN.md` | 10 | 5 (IDOR-1, IDOR-2, IDOR-3, ADMIN-1, ADMIN-2) | 2 (IDOR-4, IDOR-5) | 3 (IDOR-6, IDOR-7, ADMIN-3) |
| `classes/knowledge/BUSINESS-LOGIC.md` | 7 | 6 (BL-1 to BL-6) | 0 | 1 (BL-7) |
| **total** | **17** | **11** | **2** | **4** |

Eleven of seventeen blocks rest on a source row and have never been run. That is the honest state of the knowledge
base in the two classes the owner named first, and it is a count rather than a judgement: a block with `none` is
sourced and unrun, not rejected.
