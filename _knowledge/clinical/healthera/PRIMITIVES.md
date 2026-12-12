# healthera - two account populations on one pharmacy platform

Healthera runs a patient app and a pharmacy-side dashboard (Healthera Connect) across a large UK pharmacy network, and
takes patients from third-party referral partners. Three rows, ids 65-67, global to `_knowledge/`.

This is the thinnest vendor of the four, and the rows say so. Healthera publishes no API documentation, no
authentication guide, no advisory and no security whitepaper. What is public is a data-protection page that names the
partners patients arrive through, a pharmacist privacy notice that lists exactly what a staff account can reach, and a
product page for the staff dashboard. Every shape below is unknown, and each row carries the precondition instead, in
the form the library's rule requires.

Read `../../README.md` first for the column contract. The operator's drawing of this identity model is in
`../IDENTITY-MODELS.md`.

---

| ID | Primitive | Class | Precondition it needs | Shape, where the source gives one | Provenance | Source | Tested against | Result |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 65 | Join a pharmacy's patient list through the invitation that pharmacy sends | authz | A pharmacist account and the invite feature. The pharmacist notice documents the capability directly: a staff account can "invite your patients to register for the Healthera App". The invite is what puts a patient on that pharmacy's list, so the invite is the access decision | Unknown. No request shape is published; the capability is documented, the mechanism is not [A: none] | P | S77 V, S76 V | - | Unmeasured. The question the row asks is whether the invite is bound to the invited address or is a bearer link: if it is a link, the person holding it is the patient |
| 66 | Arrive as a partner referral and inherit the partner's assertion about who you are | authn | A live partner integration. The patient-data page names myGP, eConsult and Uber as routes patients arrive through, and says the controller relationship differs by route. Where a handoff carries an identifier the platform trusts, the partner decides who the patient is | Unknown: no request in the source. The partner handoff is the request to look for, and which identifier it carries is unconfirmed. [A: none] | P | S76 V | - | Unmeasured. Worth a lane's time precisely because the platform documents that it accepts patients from three named third parties and documents nothing about what those handoffs carry |
| 67 | Read another pharmacy's patients with a staff session | authz | A staff account at one pharmacy, and a request that names a pharmacy or a patient without the server re-deriving the staff account's pharmacy. The pharmacist notice lists what a staff account reaches: prescriptions requested by patients, and records of patient details entered by app users | Unknown: no request in the source. The request that names a pharmacy or a patient is the one to look for, and whether the server re-derives the staff account's pharmacy is unconfirmed. [A: none] | P | S77 V | - | Unmeasured. A staff session whose scope is the pharmacy is the whole tenancy model here, and the public record does not say where that scope is enforced |
