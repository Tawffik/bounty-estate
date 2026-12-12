# DUPECHECK (converted to block form, 2026-12-11)

Converted from the prose check of the same candidate (`dc_9.md`). Every field is copied from that file; nothing was re-searched. Rows that carried no date use the file's own screening date (2026-12-06).

## Record

```
searched: `"/api/v2/sd/configurations" superdrug`
where: public web search (queries as written)
when: 2026-12-06
returned: No page describes this endpoint. Results were programme listings (HackStack, BountyHunte.rs, ooosec), a product API URL that happens to be indexed, DNS tools, and the leoelsolh write-up (which does not mention `/configurations`).
```
```
searched: `'configurations/group' superdrug OR "AS Watson" API`
where: public web search (queries as written)
when: 2026-12-06
returned: Nothing. Same programme-listing and corporate pages.
```
```
searched: `Superdrug bug bounty Intigriti write-up api.superdrug.com`
where: public web search (queries as written)
when: 2026-12-06
returned: Programme listings plus the leoelsolh write-up. No second technical write-up.
```
```
searched: `'api.superdrug.com' unauthenticated OR "no authentication" finding`
where: public web search (queries as written)
when: 2026-12-06
returned: The leoelsolh write-up, programme listings, a generic OpenAPI-recon article on DEV. Nothing naming a configuration endpoint.
```
```
searched: page opened and read in full
where: https://app.intigriti.com/programs/aswatson/superdrug/detail
when: 2026-12-06
returned: (programme page, public, read signed out). Detail and Leaderboard tabs only; there is no disclosed-reports tab.
```
```
searched: page opened and read in full
where: https://app.intigriti.com/programs/aswatson/superdrug/disclosures
when: 2026-12-06
returned: returns the site's "We didn't find what you're looking for" page.
```
```
searched: page opened and read in full
where: https://app.intigriti.com/hacktivity
when: 2026-12-06
returned: returns the same not-found page. There is no public Intigriti hacktivity page to search.
```
```
searched: page opened and read in full
where: https://bbradar.io/program/Intigriti:superdrug
when: 2026-12-06
returned: , snapshot 5 Dec 2026: 28 targets in scope, **Reports 000**.
```

## Verdict

Verdict: clear. original wording: **No match found** - no endpoint match, no key match, no write-up. The keys precedent (O-03) is a different closure, not a duplicate of this endpoint.

**Bounded by our own record.** O-03 bears on the keys half: live NHS API keys in the production Video GP frontend bundle were closed out of scope as API key leakage used for insensitive activities, so the report's centre of gravity has to be the unauthenticated dump and the internal origin, not the five keys.
