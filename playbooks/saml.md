---
name: saml
description: Use when a target's login offers single sign-on and you can reach its SAML metadata or its assertion consumer service - the test is whether a Response you forged or duplicated produces a session as an identity you did not authenticate as.
triggers: [saml, samlresponse, assertion, signature wrapping, xsw, relaystate, assertion consumer service, acs, idp, sp metadata, single sign-on, sso, nameid]
class: [axis gap: auth and authz]
owner: AT-06 class knowledge
used-by: web-front, api
feeds: [playbooks/jwt-session.md, playbooks/open-redirect.md, playbooks/xxe.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/recon.md]
---

# saml

A SAML service provider trusts an XML document because the identity provider signed it. The whole of the security model
is the binding between **what was signed** and **what was read**, and every published failure of this class breaks that
binding rather than the cryptography. The same Ruby library failed it two different ways a year apart: in 2024 the
signature was verified over a node other than the one read (`CVE-2024-45409`), and in 2025 two XML parsers were allowed
to disagree about the document's structure so the verifier and the reader saw different trees (`CVE-2025-25291`). Both
are a full authentication bypass, and both are reachable with one signed document the attacker is legitimately given.

## WHEN TO USE

- A login page offers "Sign in with SSO", "Enterprise login", or a domain-based redirect, or the product documents SAML
  (GitLab, Mattermost, Zoho, most SaaS consoles, and any Ruby or Python application on `omniauth-saml` or
  `python3-saml`).
- A metadata URL answers unauthenticated. On `omniauth-saml` it is `/auth/saml/metadata`, and `/users/auth/saml/metadata`
  when Devise scopes the resource; the consumer service defaults to `/auth/saml/callback` [S3]. Take the real ACS from
  the metadata rather than from this paragraph: the product names it there.
- You hold an account on the service provider and can create a second identity. The audience, recipient and NameID arms
  need two identities you own; without them the class is unmeasurable, which is the estate's section 14c rule.
- The programme's scope names the **self-managed product** (a GitLab instance, a Mattermost server, a Zoho tenant) rather
  than the identity provider. The IdP is almost never in scope, and a finding that needs the IdP to misbehave is not
  ours to file.

## THE PRIMITIVE

The service provider receives a base64 `SAMLResponse` at its assertion consumer service and issues a session for the
`NameID` it finds after checking the signature. Four things can go wrong, and they are the four arms below:

1. **Node confusion (signature wrapping, XSW).** The signature is valid and covers one Assertion; the reader takes the
   NameID from another. The document carries two Assertions, or a nested one, and the XPath that selects "the" assertion
   is not the XPath the signature covers.
2. **Parser differential.** The verifier and the reader use different XML parsers, so the same bytes produce different
   trees: a comment inside the `NameID`, a redefined namespace prefix, a duplicate attribute, a CDATA section, a DOCTYPE.
   `CVE-2025-25291` is exactly this, ReXML against Nokogiri.
3. **No binding check on the fields that scope the assertion.** `Audience` names another service provider, `Recipient` and
   `Destination` name another ACS, `InResponseTo` names a request that was never made, `Conditions/NotOnOrAfter` is in the
   past, and the response is replayed. Each is a check that is frequently absent while the signature check is present.
4. **No verification at all.** The library does not verify the signature, or verifies it and then reads the assertion from
   the raw request anyway. `CVE-2024-45409` is the first of these.

The signed document is not a secret. Every SAML user is handed one every time they log in, and the attacker in all four
shapes is a user of the same service provider.

## THE REAL CASE

**CVE-2024-45409, ruby-saml, CWE-347, CVSS 10.0**: "Ruby-SAML in <= 12.2 and 1.13.0 <= 1.16.0 does not properly verify
the signature of the SAML Response. An unauthenticated attacker with access to any signed saml document (by the IdP) can
thus forge a SAML Response/Assertion with arbitrary contents. This would allow the attacker to log in as arbitrary user
within the vulnerable system." Affected `< 1.12.3` and `>= 1.13.0, < 1.17.0`; fixed in `1.17.0` and `1.12.3`. The CNA
title names the mechanism: "SAML authentication bypass via Incorrect XPath selector". Read at
https://cveawg.mitre.org/api/cve/CVE-2024-45409

**CVE-2025-25291, the same library, one year later, CVSS 4.0 9.3**: "ReXML and Nokogiri parse XML differently; the
parsers can generate entirely different document structures from the same XML input. That allows an attacker to be able
to execute a Signature Wrapping attack." Affected `< 1.12.4` and `>= 1.13.0, < 1.18.0`; fixed in `1.12.4` and `1.18.0`.
Read at https://cveawg.mitre.org/api/cve/CVE-2025-25291

Both cases are this file's shape: the crypto is fine, the binding is not. The second one is the reason step 4 of the test
exists as its own arm rather than as a footnote to step 3.

## THE TEST

1. **Find the endpoint, unauthenticated, and read what the metadata says about signing.** The identity host comes first,
   because SAML lives where the login lives and not where the product lives: on Hubstaff our scope read covers
   `app.hubstaff.com`, and `/login` answers 302 to `account.hubstaff.com/authorize`, a different host that our profile does
   not put in scope [I, measured 2026-12-14]. Write the identity host down and confirm it in the programme's own scope rows
   before the next request; if it is not there, the row closes as blocked rather than as a negative, because a surface we
   are not allowed to address is not a surface we measured. Then `GET /auth/saml/metadata` (or
   the product's own metadata path, taken from its docs or from the login redirect). Record `entityID`, the ACS URL, and
   whether the metadata requires signed assertions or signed authn requests (`WantAssertionsSigned`,
   `AuthnRequestsSigned`). A service provider that does not require a signed assertion is the finding at one request and
   the rest of this file does not run.
2. **Capture one legitimate Response and name every field before mutating anything.** Sign in with your own test
   identity, intercept the POST to the ACS, and decode: `echo '<base64>' | base64 -d` (inflate first with `python3 -c
   "import sys,zlib;print(zlib.decompress(sys.stdin.buffer.read(),-15).decode())"` if it came from a Redirect binding).
   Record: which element carries `ds:Signature`, the `Reference URI`, the `DigestValue`, the Assertion `ID`,
   `Conditions/NotOnOrAfter`, `Audience`, `SubjectConfirmationData/Recipient`, `InResponseTo`, and the `NameID`. The
   artifact's first table is this field list, and every arm below changes exactly one of them.
3. **The node-confusion arm.** Duplicate the Assertion, keep the original `Signature` in place, and change the `NameID` in
   the copy. Run the standard positions one at a time (the copy before the signed one, after it, nested inside the signed
   one, inside `Extensions`, inside `Advice`, with the signature moved into the copy), and record which position, if any,
   produces a session for the copy's `NameID`. **Measured on a two-assertion fixture [I, 2026-12-14]:** with the
   signature's `Reference URI="#A"` and a second Assertion `ID="B"`, an XPath of `//Assertion[1]` reads the signed
   NameID and `//Assertion[last()]` reads the attacker's, from the same bytes. Two plausible readers disagree, which is
   the whole of this class, and it is why the arm is "which node does the reader take" and not "is the signature valid".
4. **The parser-differential arm.** For each position that failed in step 3, mutate the document where two parsers
   disagree: a comment inside the `NameID` value, a namespace prefix redefined between the signature and the assertion, a
   duplicated attribute, a CDATA section, a `DOCTYPE`. Send each as its own request and record which parser the service
   provider's behaviour matches. The signal is a session, or an error that names a parser, not a 500.
5. **The field-binding arms, one at a time.** (a) `Audience` changed to a second service provider that trusts the same
   IdP; (b) `Recipient`/`Destination` changed to a second ACS on the same host; (c) `NotOnOrAfter` in the past; (d)
   `InResponseTo` naming a request you never made; (e) the same Response replayed after a successful login. Each that is
   accepted is a finding, and each is written with the field and the value.
6. **The signature-presence arms.** (a) `Signature` removed entirely; (b) the Response signed and the Assertion not, then
   the reverse; (c) a signature by a key the service provider does not trust; (d) where the SP trusts more than one
   certificate, a signature from the other one. Each is one request against step 2's document.
7. **The identity you land as.** Confirm which `NameID` the session belongs to with one authenticated request that
   returns the profile (`GET /api/v4/user`, `/api/v1/users/me`, the account page). The session, not the response body, is
   the evidence.
8. **Stop at one session as a second identity you created, then kill it and record the kill.**

**Artifact the attempt carries.** The metadata and its signing requirements, the decoded Response with the nine fields
named, the mutation that produced a session, the `NameID` the session belonged to, the authenticated read that proves
it, and the logout.

**Stop condition.** One session as an identity you created on the target. Never a real user's `NameID`, never an
administrator account you did not create, never a session you leave open. Where the only reachable identity is a real
one, the finding is written from steps 1, 5 and 6 and the session arm is not run, and the report says which arms ran.

## THE CONTROL

- **The unmodified Response, replayed once.** It produces a session as the intended identity. That proves the ACS, the
  decoding and the instrument, before any mutation.
- **A no-semantic-change mutation.** Whitespace, attribute order, or a re-serialisation that changes nothing. It is
  accepted as the same identity or refused, and either answer tells you the arm's difference is the mutation and not the
  encoding.
- **A second service provider on the same estate that validates `Audience`.** Your cross-SP Response is refused there.
  That proves the check exists somewhere, so a missing check on the first SP is a measurement rather than an assumption.
- **The metadata's own statement about signing**, read before the first forged request. Where it requires signed
  assertions and the service provider accepts an unsigned one, the gap is the finding and the forging is not needed.

## FALSE POSITIVES

- **A mutation that produces a 500, a stack trace or a SAML error page.** The parser noticed. That is a negative, and on
  some products it is an information-disclosure lead for `playbooks/verbose-error-and-debug-page.md`, not a bypass.
- **A session you obtained by signing in normally.** Every arm's session has to be traced to the mutated document in the
  same minute.
- **An identity provider you configured yourself**, on a development instance, with a certificate you hold. The finding
  is about the service provider's binding, not about your lab.
- **A `RelayState` that redirects off-site.** That is `playbooks/open-redirect.md` unless the redirect carries a token or
  a code, in which case it is the token class and the report says which.
- **An XML external entity in the assertion.** That is `playbooks/xxe.md`, and the two classes are reported separately
  even when one document carries both.
- **A session that survives logout, or a `NameID` that is trusted for authorization.** That is
  `playbooks/jwt-session.md` or `_knowledge/classes/knowledge/ACCOUNT-TOKEN-LIFECYCLE.md` territory, and mixing it into a SAML report is how
  a clean bypass gets triaged as three vague claims.
- **A "signature not verified" claim made from a Burp screenshot of a decoded assertion**, with no forged document and no
  session. The library advisories above are public: a report that restates one without a measurement on this deployment
  is a duplicate of the product's own CVE.

## WHAT IT PAYS

An authentication bypass to any account is the top of every programme's scale, and the estate's own rows say why the
class is worth a night: `C6` in `_knowledge/classes/PRIMITIVES.md` is the SAML signature-verifies-on-one-node case and
`C7` is `RelayState` as an open redirect on the IdP's own domain, both recorded as authn/SSO rows with published
instances. The cases that pay are the ones where the deployment is the product we are allowed to test and the bypass is
demonstrated on it: a self-managed instance whose version is in the affected range, with a session as an identity we
created. The cases that close as informative are three shapes: the SP is a third party's hosted service outside scope;
the bypass needs an IdP-issued signed document the attacker cannot obtain; or the report restates a public CVE with no
measurement on this deployment.

Check the product's advisories for the exact XSW position before writing: `ruby-saml`, `omniauth-saml`, `python3-saml`,
`Shibboleth`, ADFS and the Java stacks all publish their own, and a report whose position is already fixed upstream is a
duplicate by construction.

## BENCHMARK

Accepted:

- The metadata and what it says about signed assertions, or the service provider's behaviour when they are absent.
- The decoded Response with the signature reference, the assertion ID, and the NameID the reader took, named.
- The one field the mutation changed, and the session that came out of it, with the identity.
- The authenticated read that proves which account the session is.
- The version and the affected range, where the finding is version-bound.
- The arms that ran and the arms that did not, with the reason.

Rejected:

- "SAML signature not verified" from a screenshot, with no forged document and no session.
- A 500 or a parser error page presented as a bypass.
- A cross-SP or cross-tenant arm with no second service provider that validates the field.
- A finding that requires the identity provider to be misconfigured, where the IdP is out of scope.
- A public CVE restated against a version the advisory does not list.

## SOURCES

- [S1] https://cveawg.mitre.org/api/cve/CVE-2024-45409 - ruby-saml, CWE-347, CVSS 10.0, "SAML authentication bypass via
  Incorrect XPath selector", affected `< 1.12.3` and `>= 1.13.0, < 1.17.0`, fixed `1.17.0` and `1.12.3`. Read at the CNA
  record, 2026-12-14.
- [S2] https://cveawg.mitre.org/api/cve/CVE-2025-25291 - ruby-saml, parser differential (ReXML against Nokogiri) to
  signature wrapping, CVSS 4.0 9.3, affected `< 1.12.4` and `>= 1.13.0, < 1.18.0`, fixed `1.12.4` and `1.18.0`. Read at
  the CNA record, 2026-12-14.
- [S3] https://github.com/omniauth/omniauth-saml - the routes in WHEN TO USE: `/auth/saml`, `/auth/saml/metadata`,
  `/auth/saml/callback`, and the Devise-scoped `/users/auth/saml/metadata`, read 2026-12-14.
- [I] Identity-host check, measured 2026-12-14: `app.hubstaff.com/login` answers 302 to
  `account.hubstaff.com/authorize`; the estate's Hubstaff profile names only `app.hubstaff.com`, so the SSO host is outside
  the scope row we hold. The same pass probed six programmes (43 unauthenticated GETs, no redirects followed) and found no
  SAML metadata surface, one product endpoint present and unimplemented (Mattermost `/login/sso/saml`, 501) and this one
  identity host outside our own recorded scope. The reason step 1 now starts with the scope row.
- [I] Two-assertion fixture, run 2026-12-14: `Reference URI="#A"` with a second `Assertion ID="B"`; `//Assertion[1]`
  reads `victim@example.test`, `//Assertion[last()]` reads `admin@example.test`, from the same bytes. The measurement
  behind step 3.
- [I] `_knowledge/classes/PRIMITIVES.md` rows `C6` (SAML signature verifies on one node and the application reads another)
  and `C7` (`RelayState` as an open redirect on the IdP's domain), and the captures
  `_knowledge/sources/captures/x12-cleo-saml-rce.md`, `x11-saml-relaystate.md` and `x10-ps-fragile-lock.md` that carry
  the published instances.
- [S4] https://portswigger.net/research/the-fragile-lock - "The Fragile Lock: Novel Bypasses For SAML Authentication",
  held in this estate as `_knowledge/sources/captures/x10-ps-fragile-lock.md`: the XSW position set, namespace confusion
  without DTDs, attribute pollution and void canonicalisation, with 1.12.4 and 1.18.0 named as the patches for the earlier
  Ruby-SAML DTD work. The source of step 3's positions and step 4's mutations.
- [I] `_knowledge/clinical/meddbase/PRIMITIVES.md` (`GetSSOLoginDetails`, the partner-portal SSO login token) and
  `_knowledge/clinical/IDENTITY-MODELS.md` - the estate's own single-sign-on surface notes. No target profile in
  `_knowledge/targets/` names a SAML endpoint today, so step 1 of this test is also how the surface gets recorded for the
  first time.
