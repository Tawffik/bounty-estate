# zava - the identity provider in front of a telemedicine estate

ZAVA (Health Bridge Limited in the UK, Health Bridge Medical Limited in Ireland) runs online-doctor services across the
UK, Ireland, Germany, France and Spain, and operates a UK retailer's online doctor site under that retailer's brand.
Its patient identity sits behind `auth.zavamed.com`, an Amazon Cognito user pool, and its clinician side sits on a
separate host. Two rows, ids 63-64, global to `_knowledge/`.

Two rows is the honest number. ZAVA publishes no engineering documentation of its authentication, no advisory, and no
security whitepaper; what is public is a privacy notice that states the account model in the language of data
protection, a `security.txt` that names a disclosure channel, and a technology profile that confirms the hosts. The
mechanism rows below therefore cite AWS documentation for how the component behaves and say plainly that ZAVA's
configuration of it is unverified. Nothing here is a claim about ZAVA's deployment.

Read `../../README.md` first for the column contract. The operator's drawing of this identity model is in
`../IDENTITY-MODELS.md`.

---

| ID | Primitive | Class | Precondition it needs | Shape, where the source gives one | Provenance | Source | Tested against | Result |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 63 | Keep using a revoked token until it expires | session | An API that verifies the pool's JWTs locally against its published keys instead of asking the pool on every request, plus a token issued before revocation. AWS states that revoked tokens "will still be valid if they are verified using any JWT library that verifies the signature and expiration", which makes the revocation window a property of the verifier, not of the issuer | None from ZAVA. The mechanism comes from the identity provider's own documentation: revocation is per refresh token through `RevokeToken`, `GlobalSignOut` revokes all of a user's refresh, ID and access tokens, and revocation of the token the partner holds is the question the row leaves open [A: S73 "RevokeToken revokes all access tokens for a given refresh token, including the initial access token from interactive sign-in." captures/aws-cognito-revocation.md] | D | S73 V, S72 V | - | Unmeasured, and unmeasured at the vendor too: nothing public says whether ZAVA's APIs verify locally or per request, or whether token revocation is enabled on its app clients. The row is a question with a mechanism attached |
| 64 | Survive a suspension with a session that was already open | session | A suspended account and a session opened before the suspension. ZAVA's privacy notice says the account "cannot be deleted but suspended which means that access is revoked", which makes suspension the only account-level revocation a patient can ask for | None published. No request in the source. [A: none] | P | S70 V | - | Unmeasured. The row exists because the notice makes suspension the revocation path. Whether suspension closes live sessions, or only refuses the next login, is exactly what nobody has published, and it is the difference between revocation and a flag |
