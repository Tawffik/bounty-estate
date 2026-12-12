# The clinical four: how each vendor's identity actually works

Four vendors, four identity models, and only one of them is written down by its vendor. This file draws each one the
way an operator needs it: where the session lives, what carries it on the wire, which component decides whether it is
valid, what the vendor says about how long it lasts and how it is revoked, and what is inference rather than fact.

The register is thin and uneven. Meddbase documents its credential model in detail and its lifetime and revocation
almost not at all. ZAVA documents nothing technical, so its rows rest on AWS documentation for the component plus a
privacy notice that happens to describe the account model. HealthHero documents the enrolment flows in member-facing
documents. Healthera documents nothing technical at all. Ten of the sixteen rows in the four stack files have no
published request shape and say so in the row.

One rule holds for every drawing below and for anything a lane does next: nothing here needs another person's record.
Each model is answerable with the operator's own account, its own session and synthetic data.

---

## meddbase - two credential layers, one gateway

```
  browser (portal JS, vendor library)                  api.meddbase.com
        |
        |  client-key   (query parameter, or a cookie named Client-key)
        |-------------------------------------------------->  is this a known client?
        |
        |  username + password  (is-oh selects patient or referral portal)
        |-------------------------------------------------->  login
        |<--------------------------------------------------  SessionID + Token
        |
        |  x-session-id + x-token   (current)
        |  ASP.NET_SessionId cookie / SessionId body / token query  (deprecated, still accepted)
        |-------------------------------------------------->  is this session live, does the token match it?
        |<--------------------------------------------------  data for the person the session was opened for
```

**Where the session lives.** Server-side, in the vendor's ASP.NET application, keyed by a session identifier. The
client holds the identifier and repeats it. The CSRF token is a second value, minted per session and returned by login.

**What carries it.** Today, two headers: `x-session-id` and `x-token`. The documentation states that the older
carriers are still supported and calls them deprecated: the `ASP.NET_SessionId` cookie, a `SessionId` field in the
POST body, and the CSRF token as a `token` URL parameter or `Token` body field. Separately, the client key travels as
a `client-key` query parameter or a `Client-key` cookie.

**Which component validates it.** The API gateway in front of the patient-portal application. It checks the client key
on every request, then the session and the CSRF token on every request that needs a person's context. An invalid token
raises a named exception rather than a generic refusal.

**Lifetime, as documented.** Inactivity-based. `ValidateLogin` returns `RemainingTime` in seconds, and the vendor's own
example is 569, which puts the window near ten minutes. The same page states that calling it keeps the session active,
so a holder can renew indefinitely. No absolute maximum lifetime appears in the public API.

**Revocation, as documented.** Logout closes the security context the caller holds. Nothing in the public API closes
every session for an account, and nothing states that a password reset or a password change invalidates live sessions.
That is an absence in documentation, not a demonstrated absence in the product, and the stack file records it that way.

**Two more facts that shape the model.** Two-factor authentication is per client: the vendor's data-protection page
says clients "have the option of enabling" it, so the factor is a setting one clinic can leave off on a system that
holds many clinics' records. And single sign-on hands a session over as a `loginToken` guid that lives for twenty
seconds, which makes that token a bearer credential with a very short fuse.

**Inference, labelled.** That the gateway re-derives the caller's clinic from the session rather than from a parameter
is an assumption. The documentation never shows a request that names a clinic, which is weak evidence that it does not
need one.

**The first question.** Does a password reset close live sessions, and is there any path that closes all of them? Why
this one: it decides whether a captured session identifier is a one-off or a durable credential, and whether the
ten-minute inactivity window is the only bound on it. It is answerable from one account with no patient data: open a
session, reset the password through the normal flow, then present the old session identifier once and read the answer
from the response.

**Chain candidate, not run.** One account: sign in twice in separate sessions, reset the password through the normal
flow, then present session A's `x-session-id` and `x-token` to `GET /patientportalapi/auth/validate`. A 2xx means a
reset does not close live sessions and a captured identifier survives a credential change; a 4xx means the reset closes
them, the session is a one-off, and the row is settled before anyone spends a day on session theft.

**Actable is not in scope.** Whether any site that embeds the portal sits inside a programme we are in is a separate
question, answered before a request is spent. If the answer is no, this row stays knowledge and is not tested, and the
report says that rather than treating the read as a near miss.

---

## zava - a hosted identity provider in front of the clinical app

```
  patient site (branded host, or zavamed.com)          auth.zavamed.com  (Cognito user pool)
        |                                                    |
        |  redirect to the hosted UI  ---------------------->
        |  <-------------------  code, then tokens: ID, access, refresh
        |
        |  bearer access token  --------------------------->  the app's API
        |                                                     verifies signature and expiry,
        |                                                     locally or against the pool
        |
  clinician side: teleconsultation.zavamed.com, a separate host, model not public
```

**Where the session lives.** In two places, and this is the part that matters. The user pool holds the authoritative
session and issues tokens; the hosted UI holds its own session cookie on the auth host, which is what makes a second
sign-in silent. The application holds the tokens. Where it holds them, and whether the refresh token is in browser
storage or an httpOnly cookie, is not public.

**What carries it.** A bearer access token on API calls, an ID token for identity claims, and a refresh token for
renewal. This is the standard OIDC shape, and the component's behaviour is documented by AWS, not by ZAVA.

**Which component validates it.** Two components, and the split is the question. The pool validates credentials. The
API validates the token: either by verifying the signature against the pool's published keys and reading the expiry, or
by asking the pool. AWS states the consequence plainly: a revoked token "will still be valid if they are verified using
any JWT library that verifies the signature and expiration". So a locally-verifying API has a revocation window that
equals the token's remaining life.

**Lifetime, as documented.** Per pool configuration. AWS documents the settings, and the values for ZAVA's pool are not
public, so no number here would be sourced. The privacy notice does not discuss session length at all.

**Revocation, as documented.** AWS gives four routes: `RevokeToken` for one refresh token and the tokens it minted,
the `/oauth2/revoke` endpoint for the same, `GlobalSignOut` for everything a user holds, and `AdminUserGlobalSignOut`
for the same from the server side. Revocation works only in app clients where it is enabled. ZAVA's privacy notice
gives the account-level route a patient can reach: the account "cannot be deleted but suspended which means that
access is revoked". Suspension is therefore the revocation path in the product, and whether it reaches live tokens is
the open question.

**What else is public and what it is worth.** `security.txt` names `security@zavamed.com` and a disclosure policy host;
the policy host did not resolve from here on 2026-12-07, so the policy itself is unread. A third-party technology
profile confirms `auth.zavamed.com` and `teleconsultation.zavamed.com` exist and that the estate is on AWS; it does not
name the identity product, so the Cognito attribution rests on the briefing that set this lane and is carried here as
attribution, not as a reading.

**The first question.** Is token revocation enabled on the app clients, and does the API verify tokens locally or
against the pool? Why this one: those two settings together decide whether signing out, or being suspended, ends
access now or at the end of a token's life, and every other session question on this estate is downstream of that. It
is answerable with one account: sign in twice, revoke one refresh token, then present the access token it minted.

**Chain candidate, not run.** One account: sign in twice, revoke the first refresh token at `/oauth2/revoke`, then
present the access token that refresh token minted to any authenticated call before it expires. A 200 means the API
verifies locally and the token outlives its own revocation by its remaining lifetime; a 401 means revocation is
enforced where the data is served and suspension is a real kill switch.

---

## healthera - two populations, and nothing written down

```
  patient app  ---\
                   >---  Healthera platform  --->  Healthera Connect (pharmacy staff dashboard)
  partner referral (myGP, eConsult, Uber) ---/            email + password at connectme.healthera.co.uk
                                                          scope: that pharmacy's patients
```

**Where the session lives.** Not public. No API documentation, no authentication guide, no engineering writing.

**What carries it.** Not public. The staff dashboard presents an email-and-password form and a password reset; the
patient app is a mobile client. Both statements come from public product pages and neither says what the session is.

**Which component validates it.** Not public.

**Lifetime and revocation.** Not public. Nothing in the vendor's material discusses session length, sign-out, device
management or revocation.

**What the vendor does document, and why it is enough for three rows.** The account topology. There are two
populations, patients and pharmacy staff, and the staff notice lists exactly what a staff account reaches:
prescriptions patients requested, and records of patient details that app users entered. The same notice documents
that a staff account can invite patients to register for the app, which makes the invite an access decision. And the
patient-data page names three third-party referral partners and says the controller relationship differs by route,
which means the platform accepts patients arriving from outside and treats each route differently.

**The first question.** What binds a staff session to one pharmacy? Why this one: the pharmacy is the tenancy
boundary for a patient list that a pharmacist can read and act on, so every other question about this estate is
downstream of where that scope is enforced. It is answerable from one staff account: read the account's own patient
list, then look at whether the pharmacy is a property of the session or a value the client sends.

**Chain candidate, not run.** One staff account: read the account's own patient list, then compare the identifier that
scopes it - a session claim, a header, or a path segment - with a second pharmacy's identifier visible on the same
page. If the scope is a value the client sends, the row applies; if it is absent from every request, the scope is held
server-side and the row does not.

---

## healthhero - three products, three enrolments, one gap in common

```
  scheme member document (shared code) --> per-scheme host --> reset password --> account
  organisation enters an email         --> invite link     --> sign-up        --> account
  organisation issues a code           --> portal step 1   --> verify code    --> account
```

**Where the session lives.** Not public for any of the three products. The My HealthHero portal is a client-rendered
single-page application served as a shell; what it does after the shell loads is not observable without an account and
was not observed here.

**What carries it.** Not public.

**Which component validates it.** Not public.

**Lifetime and revocation.** Not public for sessions. Account deactivation is documented in the Symbio notice: the
account stays accessible for the life of the organisation's contract, then is deactivated, and deactivation removes
access and anonymises the data. That is an account lifecycle, not a session one.

**What the vendor does document, and why it is the interesting part.** Three enrolment paths, and in two of them
eligibility is proved by a code or a link rather than by a per-person invitation. A 2026 scheme benefits document
tells members to click reset-password and register with a shared scheme code on a scheme-specific host. My HealthHero
asks for an activation code before an account exists. Symbio has the organisation enter the patient's email and the
patient complete sign-up from the link. In all three, the binding between the person and the organisation is a value
that can be copied.

**What the independent record shows.** The only third-party document naming HealthHero is a penetration-testing case
study, and its published scope is the Microsoft estate: Azure configuration, internal infrastructure, Microsoft 365,
VDI, mobile applications, cloud build review. Whatever assurance that gives, it is not a statement about the
patient-facing API.

**The first question.** Is the scheme or activation code bound to the person, or only to the scheme? Why this one:
it is the only eligibility proof in two of the three enrolment paths, and it decides whether holding the document is
enough to open an account in a health service. It is answerable with the operator's own eligibility and one account:
register twice from the same code and see whether the second attempt is refused.

**Chain candidate, not run.** One eligible account and one code: register once with the scheme code, then attempt a
second registration with the same code and a different address you control. Refused means the code is single-use and
bound; accepted means the document is the credential and the code is reusable across the scheme.
