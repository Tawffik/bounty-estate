# healthhero - enrolment by code and by invite across three patient products

HealthHero runs virtual GP and mental-health services for insurers, employers and police schemes, under several
product names: GP24, My HealthHero, and Symbio. Three rows, ids 68-70, global to `_knowledge/`.

The GP24 host that older records carry, `gp-24.com`, did not resolve on 2026-12-07. The product is served on
per-scheme hosts under `gp24.co`, and a 2026 member benefits document names one of them (`S81`). Any map that still
lists `gp-24.com` as the host is pointing at a dead name.

The interesting thing here is not a vulnerability, it is the enrolment model. HealthHero's public material shows three
different ways an account comes into existence, and in two of them the thing that proves eligibility is a code or a
link rather than a per-person invitation. That is a design choice with a precondition attached, which is what these
rows record. No advisory, CVE or independent writeup naming HealthHero surfaced; the one independent document is a
penetration-testing case study whose published scope is the Microsoft estate rather than the patient-facing API.

Read `../../README.md` first for the column contract. The operator's drawing of this identity model is in
`../IDENTITY-MODELS.md`.

---

| ID | Primitive | Class | Precondition it needs | Shape, where the source gives one | Provenance | Source | Tested against | Result |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 68 | Create an account from a shared scheme code and the password-reset form | authn | A scheme code that is printed in member documents and shared across every member of that scheme, plus the per-scheme host. A 2026 member benefits document instructs: "On first use, click Reset Password to create an account and use code TV25 to register". Account creation is the password-reset flow, and the code is what proves eligibility | The member-facing sequence, no request shape: reset password, then register with the scheme code, on a scheme-specific subdomain of the service host [A: none] | P | S81 O | - | Unmeasured. The code is shared by construction, so the only per-person factor in enrolment is control of the email address. Whether the code is bound to the scheme, single-use, or reusable by anyone who reads the document is not published |
| 69 | Redeem an activation code to open a portal account | authn | An activation code issued by an organisation. The public registration page for My HealthHero asks for one before an account exists: step 1 is "Verify activation code", and the page offers a route for members who cannot find theirs | Unknown; the observed page is a client-rendered shell and the code check happens after it loads. No request in the source. [A: none] | P | S83 V | - | Unmeasured. Same question as row 68 in a different product: what the code is bound to, and whether it survives being shared |
| 70 | Enrol through an emailed link that the organisation triggers | authn | An organisation that enters a patient's email address, and a link that completes sign-up. The Symbio notice describes it directly: the organisation inputs the email, the user receives a link to the app and a sign-up page, and completes the account there. The link is the only thing binding that account to that organisation | Unknown. No request in the source. [A: none] | P | S80 V | - | Unmeasured. If the link is not bound to the address it was sent to, a forwarded link enrols the wrong person into a health service; if it is, the row is uninteresting. That is the whole question |
