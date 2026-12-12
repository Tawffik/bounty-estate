run 2026-12-09 by the web lane, our own measurement, not a public source

The run record committed at `programmes/superdrug/03-evidence/UPLOAD-U1-2026-12-09.md`, copied verbatim below
including its own provenance block and the verdict the lane added to it the same day. One request was made: a `POST`
with an empty multipart body. No file was sent, nothing was created, and the record says so in its own words.

**Route correction, 2026-12-09 09:54 EET.** The block below is the record as it now stands. The lane changed one
line in it: the read-back route was written `/v3/mckesson/photosubmissions`, and it is `/v3/mckesson/photo-submissions`,
the form the application's own bundle names at
`programmes/superdrug/01-recon/automation/extracted/js/endpoints.txt` line 84. The unhyphenated form appears nowhere in
that extract, so it was a transcription error and not a measurement. Whether the server answers the unhyphenated path
has not been tested: it is recorded as an unverified variant, and it is not a negative result. The POST route at line 85,
`/v3/mckesson/photosubmit`, is unchanged and was never in question.

```
map_missing: no SYSTEM-MAP.md row covers the pharmacy file receiver. POST /api/v3/mckesson/photosubmit came from the application's own bundle list, never from a map row
primitive: none used. The nearest is C64 (a route that answers without the session its siblings require) and this run did not test it
date: 2026-12-09
asset: app.pharmacy.superdrug.com
class: file upload
lane: web
owner: agent-01M9B7M82DERYXX22BT7469J88

# Upload block U1, first request - 2026-12-09 02:19 EET

Transport: **T1** - a tab on `https://app.pharmacy.superdrug.com`, same-origin fetch with `credentials:"include"`.
`Token` read from `localStorage.access_token` on that host, never assumed. **User-Agent not set** (no page context can
set it). Attribution by origin and account only. Standing 4 seconds between requests.

## Session, established before the request

The vault entry "Superdrug Pharmacy app (Intigriti)" signs in as `0xtefasoliman+ph1@intigriti.me`, which is a **different
account from the storefront test account** (`+sd1`) used for the www and api rows. The flow is passwordless: email, then
a one-time code mailed to the alias, then the application. After the code was accepted the tab landed on
`/prescriptions/prescriptions` and `localStorage` held `deviceId, otpEmailSentTimestamp, access_token, userId, otpEmail,
username`. `access_token` is 847 characters. The sheet said the key is `access_token`; that is what was read, and the
four other keys are recorded because they were not in the record.

No Cloudflare interstitial appeared on `/login`, `/account` or the authenticated app pages from config-c tonight, so the
dossier's headless-browser interstitial note does not reproduce on this path with this config.

**Status of the `file` field name: UNTESTED, not confirmed.** Validation stopped at `pharmacyId` and `patientId` before any file check ran, so nothing in this file verifies that `file` is the field the route reads. Do not read the sheet's `file` guess as verified by this run.

## U1 control, request 1 (no file)

    POST /api/v3/mckesson/photosubmit
    Token: <access_token>, client-id: RqPzYXQQHWrQEVZ, api-version: 3.5.0, app-platform: web-app
    Accept: application/json
    body: new FormData()   (empty, no file, no Content-Type set by hand)

Answer: **422**, `application/json; charset=utf-8`, 137 bytes, 814 ms:

    {"type":"UnprocessableEntity","message":"pharmacyId must be a string, patientId must be a string","timestamp":"2026-12-09T00:19:52.585Z"}

## What this establishes

- The route is **processed by the application**, not by the edge and not by Cloudflare: a JSON validation error with a
  timestamp is the handler talking. That is the control the sheet asked for, and it passed.
- The route's required fields are `pharmacyId` and `patientId`, both strings. **Neither is in the record**, and neither is
  the file field name: validation stopped at these two before reaching any file check, so the field-name question is
  still open and a `file` guess is still untested.
- Nothing was created. An empty multipart body that fails validation stores nothing, and no clinical record, patient or
  prescription was invented.

## Next, in order

1. `pharmacyId` and `patientId` have to come from the account's own data, not invented: read them from the app's own
   state (a real pharmacy link on this account, `userId` in localStorage) before the next request. Inventing an id is how
   a test creates a record against a stranger's pharmacy.
2. Only then does the file field name matter: the first attempt with a file should be `file`, and a 422 naming the real
   field is the answer that fixes it and is itself proof of processing.
3. Read-back: `GET /api/v3/mckesson/photo-submissions` - **hyphenated, because that is the form the application's own
   bundle names** (`01-recon/automation/extracted/js/endpoints.txt` line 84; the hunter queue carries the same form at
   line 769). `SERVICE-MAP-2026-12-07.md` line 89 and the upload sheet both render it unhyphenated, and that rendering is
   a transcription, not a measurement: the extract contains no `photosubmissions` entry at all. Whether the server also
   answers the unhyphenated path is untested, so the two are recorded as one bundle route plus one unverified variant,
   not as two endpoints. Then the object id from this session, from another account's session, and logged out.

## Verdict on the ids: blocked by design, not by a missing step

Searched the programme pack for a test pharmacy, test patient, test store, demo branch or sandbox tenant for
`app.pharmacy.superdrug.com` or the McKesson photosubmit path. **There is none.** What the pack establishes:

- `00-brief/TEST-ACCOUNTS.md` lines 8-45: the accounts we hold are storefront accounts (`+sd1`, `+sd2`, `+sd3`, plus A and
  B for history). No pharmacy-app account is listed there at all, and no pharmacy, patient, store or link id appears
  anywhere in the file.
- `00-brief/PROGRAMME.md` lines 113-117 ("Credentials for apps"): self-registration is allowed on the e-commerce
  applications and must use an `@intigriti.me` address. The programme supplies no fixtures; the same brief's healthcare
  rule says not to create real appointments or medicine orders.
- `SERVICE-MAP-2026-12-07.md` lines 84-90: the route that would carry a link exists - `/v3/mckesson/patients/links/latest` -
  but nothing in the pack supplies a value for it, and no note anywhere names a McKesson test pharmacy or patient.
- The signed-in ph1 state holds no candidate: `__NEXT_DATA__` contains none of `pharmacyId`, `patientId`, `pharmacy_id`,
  `patient_id`, the prescriptions page offers only "Add your first medicine", and there is no pharmacy picker listing
  programme-provided test data. The only pharmacy-ish links in the app's own navigation are the onlinepharmacy subdomain
  and `/prescriptions/add-medicine`.

**So the block closes here, as blocked by design.** The measured facts stand as they are: the endpoint is processed by the
application and answers 422 `application/json` naming `pharmacyId` and `patientId` as required strings. Advancing it would
mean aiming a request at a pharmacy that is not the user's, and that is where this stops.

**Reopening condition, stated so nobody has to rediscover it:** the programme publishes a test pharmacy and patient pair,
or supplies a sandbox tenant for the McKesson path. Until then every row behind U1 is unmeasurable on this account, and
`file` remains an untested guess.
```
