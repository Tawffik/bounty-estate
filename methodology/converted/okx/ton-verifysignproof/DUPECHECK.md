# DUPECHECK (converted to block form, 2026-12-11)

Converted from the prose check of the same candidate (`dc_3.md`). Every field is copied from that file; nothing was re-searched. Rows that carried no date use the file's own screening date (2026-12-07).

## Record

```
searched: `coins/ton/connect.go` at `main`, read 2026-12-07
where: **a. Vendor fix trail**
when: 2026-12-07
returned: **Not fixed.** `VerifySignProof` still builds the message from the caller's `addr`, verifies, returns nil. `CheckPubKeyAddress` exists in `coins/ton/address.go` and is called from nowhere in the repository (code search, 2026-12-07: one hit, its own definition). `CHANGELOG.md` carries no entry for it
```
```
searched: web search for the module, `VerifySignProof`, TON proof verification, 2026-12-07
where: **b. CVE / NVD for the product and the class**
when: 2026-12-07
returned: no CVE or advisory found naming this function or this module. A full NVD pass was not run, because the two grounds below close the candidate first
```
```
searched: same pass, 2026-12-07
where: **c. Public write-ups**
when: 2026-12-07
returned: nothing found
```
```
searched: `hackerone.com/okg/hacktivity?queryString=ton`, 2026-12-07
where: **d. Programme hacktivity**
when: 2026-12-07
returned: **the programme discloses nothing**: the filter returns an empty state, and the disclosure guidelines forbid publishing bugs "for the moment". Recorded as a result, not a pass
```
```
searched: `okx/go-wallet-sdk` issues, 2026-12-07
where: **e. Vendor public issue tracker**
when: 2026-12-07
returned: **`#141` "TON proof verification does not bind the supplied public key to the claimed address", opened 2026-09-06.** Publicly reported, same mechanism, same file. Issue state (open or closed) was not read from the page body; the code above shows the mechanism still present at `main` today
```
```
searched: `programmes/okx/recon/WEB3_FINDINGS_STATUS.md` (updated 2026-11-24), `PIVOT_AFTER_DUPLICATE.md`, `_shared/OWNER-DIRECTIVES.md`
where: **f. Our own repos**
when: 2026-11-24
returned: **already submitted by us and closed by the programme as a duplicate** of the address-binding class, with the Bitcoin BIP-322 and Cardano `VerifyMessage` variants. `PIVOT_AFTER_DUPLICATE.md` says in terms: stop reporting address-binding variants, the programme has seen the class. His own instruction at 02:41, 02:42 and again at 12:11 EET on 2026-12-07 puts anything already reported out of the work
```
```
searched: not applicable
where: **g. Sister programmes on the same codebase**
when: 2026-12-07
returned: the asset belongs to one programme
```

## Verdict

Verdict: duplicate. original wording: **KNOWN-OPEN** - the mechanism is publicly filed against the same repository and still in the code, and the programme has already closed this mechanism as a duplicate. Recorded here as `duplicate` because the gate has no separate known-open bucket.
