# DUPECHECK (converted to block form, 2026-12-11)

Converted from the prose check of the same candidate (`dc_8.md`). Every field is copied from that file; nothing was re-searched. Rows that carried no date use the file's own screening date (2026-12-06).

## Record

```
searched: web search for the Playbooks plugin plus each of the three terms (incoming webhook URL, run read permission, status updates), then the record itself opened: openadvisories.org/vuln/CVE-2026-8821, /CVE-2026-6343, github.com/advisories/GHSA-7PF2-9C95-W332, and docs.mattermost.com/security-guide/security-updates
where: Vendor advisories and CVE records
when: 2026-09-14
returned: CVE-2026-8821 (MMSA-2026-00677, published 2026-09-14, CVSS 7.1) is the run **owner field** at run creation letting a channel member add an arbitrary user to a restricted channel. CVE-2026-6343 (MMSA-2026-00591, published 2026-05-18) is public/private playbook **visibility** in the list endpoints, fixed in 11.6.0. CVE-2026-3473 (published 2026-05-26) is file ownership in the **Boards** API. None of the three is this finding's route.
```
```
searched: the Playbooks repo's pull requests, by search
where: The plugin's own repository
when: 2026-06-11
returned: `Tighten Playbooks run access checks` (PR #2297) opened 2026-06-11 and still open; `Consolidate use of PermissionsService` (PR #2217) merged 2026-03-20. Neither closes this route.
```
```
searched: the Mattermost programme page on Bugcrowd (bugcrowd.com/engagements/mattermost-mbb-public), as read by the money-map lane on 2026-12-06
where: The programme's disclosed reports
when: 2026-12-06
returned: The programme's statistics are public (261 rewarded, $329.41 average); its disclosed submissions are not listed to a reader who is not signed in, so this column is **not closed**. That is stated rather than papered over: a triager who finds a disclosed duplicate will have found it somewhere this check could not read.
```
```
searched: this repository, every `_SUBMITTED.md` row and every other Mattermost package
where: Our own record
when: 2026-12-06
returned: No row and no other package describes this route. The four Mattermost packages cover four different routes and do not overlap each other.
```

## Verdict

Verdict: duplicate. The file's own closure-row read on 2026-12-09 records that O-17 bears and that this candidate must not be filed as it stands: the programme closed the same missing check, a Playbooks run read that decides from the run alone and hands back content written in a private channel, as a duplicate of an existing report, and the status updates this candidate reads are the content that prior report was about. The header line saying NEW was written on 2026-12-06, before that row was read, and it is not the verdict.

**Merged copy.** A second copy of this check sat in another folder only to satisfy scripts/zt_prove.py. It adds no new search and no new source; its one addition is the O-17 closure row, which is the verdict above. That copy is deleted, and this file is the only one.
