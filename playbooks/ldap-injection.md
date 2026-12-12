---
name: ldap-injection
description: Use when a login or a directory search builds an LDAP filter from user input - a staff login, a people search, a group lookup - and a wildcard or a bracket changes what the filter matches.
triggers: [ldap, directory, filter injection, wildcard, staff login, people search, active directory]
class: [axis gap: injection; none in the axis]
owner: AT-06 class knowledge
used-by: web-front
feeds: [playbooks/wordpress-authz.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/api-contract-first.md]
---

# ldap-injection

No LDAP surface has been identified on this estate. The pharmacy host authenticates with WordPress capabilities and the
OCC surface uses its own token flow [I, `playbooks/wordpress-authz.md`, `playbooks/jwt-session.md`]. The one plausible
route is a staff or intranet login on a host from the estate's inventory, which is why this file exists in short form: it
is a file to open when such a host appears, not a claim that one was tested.

## WHEN TO USE

- A login on a corporate-shaped host (intranet, staff, admin, `sso-`, `portal-`) where the application is not the
  storefront.
- A people search, address book, group membership lookup, or org-chart widget.
- An error names an LDAP library or attribute: `invalid DN`, `LDAPException`, `(&(objectClass=user)`.
- A wildcard in a search field returns more than an exact string does, which is the tell that the value sits inside a
  filter rather than being compared to it.

## THE PRIMITIVE

The filter is a string the application assembles: `(&(uid=<input>)(userPassword=<input>))`. Three characters carry
meaning inside it: `*` (wildcard), `(` and `)` (filter boundaries), and `\` (escape). A `*` in the uid position makes the
uid clause match any entry; `)(|(uid=*` closes the clause and opens a new one. It is the same concatenation as `sqli` with
a filter grammar instead of SQL.

## THE REAL CASE

**GHSA-hv3x-4w38-r92m, Roxy-WI, published 2026-04-18, High**: with LDAP authentication enabled, the application
"constructs an LDAP search filter by directly concatenating the user-supplied login username into the filter string
without escaping LDAP special characters", so an unauthenticated attacker injects filter metacharacters into the username
field, the directory returns an unintended entry, and authentication is bypassed with no password. The advisory names the
vulnerable function and lines (`app/modules/roxywi/auth.py:61-98`), affects versions up to v8.2.6.3, and lists no patched
version. https://github.com/roxy-wi/roxy-wi/security/advisories/GHSA-hv3x-4w38-r92m

The lesson is what THE TEST encodes: the injection is in the *username* field and the proof is a login that succeeds, not
a search that returns more rows. A wildcard search is the cheap probe; a successful login is the finding.

## THE TEST

1. Baseline the login with a valid credential and with a wrong password. Record status, body and whether a session is
   set. That is the artifact.
2. Wildcard probe in the username, on the login form first: `*`, then `admin*`. A login that changes state, or a result
   set that grows to the whole directory, is the lead.
3. Filter-break probe: a username that closes the filter's uid clause and opens a new one, with any password. A success
   where the baseline is a failure is the finding, and this is the Roxy-WI arm.
4. Error-based read: a value that breaks the filter (`(`, `\`) produces a filter-syntax error naming the attribute, which
   gives you the filter shape without extraction.
5. Attribute probe only after step 3 confirms: one attribute per request, to learn which attributes exist.
6. Confirm the same payload against a second account you own, in a second session.

**Artifact the attempt carries.** The baseline pair (valid credential, wrong password), the confirming request, and the
session or result count each produced.

**Stop condition.** Stop at the first authentication that succeeds, or the first search returning entries outside your
own. Do not dump the directory: it holds the programme's own staff, and the finding is complete without it.

## THE CONTROL

- **The impossible value.** A username that cannot match returns the failure in the same minute. That pair makes a
  wildcard result a finding.
- **A field the application escapes.** A sibling field in the same form that treats `*` as a literal proves the server
  escapes one input and not the other.
- **The valid credential still works.** The legitimate login succeeds in the same session.

The edge gate is `playbooks/edge-vs-app.md` and is not restated.

## FALSE POSITIVES

- **Documented prefix search.** A search box that does prefix matching returns many results for `a*` by design.
- **A cached result set.** Buster, and a different session.
- **A filter error surfaced as a generic 500.** The filter may never have been built from your input.
- **A login that succeeds because the password check is skipped for empty input.** Test the empty password with no
  injection first, which is the cheapest control in this file.
- **An SSO redirect read as a successful login.** The session is the identity provider's, not the directory's.

## WHAT IT PAYS

Authentication bypass into a directory-backed application, and read access to the directory: staff names, addresses,
group membership and the attributes that describe internal structure. On a retail estate the staff directory is the
interesting target, not the customer store.

## BENCHMARK

Accepted:

- A login that succeeds without a valid password, shown beside the same login failing with a wrong one, in the same
  minute.
- The filter shape, demonstrated by a syntax error that names the attribute, so triage can see the concatenation.
- The account reached named by its role, not by dumping the directory.
- The authentication backend named (LDAP, Active Directory, an SSO gateway with an LDAP store).

Rejected:

- A search that returns more rows than expected with no authentication consequence.
- A wildcard result on a form documented to do prefix matching.
- A generic 500 with no filter error.
- A successful login that came from a session cookie or an SSO redirect rather than the directory.
- A directory dump, which converts a clean finding into a data-protection incident.

## SOURCES

- [S1] https://github.com/roxy-wi/roxy-wi/security/advisories/GHSA-hv3x-4w38-r92m - the case: username concatenated into
  the filter, unauthenticated bypass, vulnerable lines named.
- [S2] https://owasp.org/www-project-web-security-testing-guide/v42/4-Web_Application_Security_Testing/07-Input_Validation_Testing/06-Testing_for_LDAP_Injection - the filter-break payloads in step 3 and the search-filter example.
- [S3] https://cheatsheetseries.owasp.org/cheatsheets/LDAP_Injection_Prevention_Cheat_Sheet.html - the escape set (`*`,
  `(`, `)`, `\`, NUL), which is what a correctly escaped field looks like and therefore the control in step 2.
- [I] No LDAP surface identified on this estate (read 2026-12-10).
