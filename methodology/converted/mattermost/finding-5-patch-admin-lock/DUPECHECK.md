# DUPECHECK - finding-5-patch-admin-lock

Converted to block form on 2026-12-11. The blocks dated 2026-12-05 are copied from the original prose check of the same candidate; nothing there was re-searched. Blocks dated 2026-12-11 are the pass run on that date.

## Record

```
searched: the fix commit that introduced the admin-only edit lock, read to see what it converted
where: mattermost-plugin-playbooks, CF-9 #2257 745f28b7 (26 May 2026)
when: 2026-12-09
returned: it converted updatePlaybook, duplicatePlaybook and the four property-field handlers from PlaybookManageProperties to PlaybookEdit; the PATCH handler did not exist yet and was added two days later in 1129fb51 (CF-2, #2255) carrying the older check.
```
```
searched: the sibling permission commits, read to see whether any covers these three fields
where: CF-4 #2258 a9703b62 and the PATCH handler's own history
when: 2026-12-09
returned: CF-4 added OwnerGroupOnlyActions inside PlaybookModifyWithFixes and did not touch run_number_prefix, channel_name_template or channel_name_template_locked, and did not touch the PATCH handler.
```
```
searched: published Mattermost Playbooks advisories naming admin_only_edit, run_number_prefix, channel_name_template or a PATCH permission check
where: vendor security-updates list and the GitHub Advisory Database
when: 2026-12-09
returned: nothing matches; the playbooks advisories found are CVE-2026-4286 / MMSA-2025-00552 (team change through PUT), CVE-2026-6343 / MMSA-2026-00591 (public/private read check) and CVE-2026-4055 / MMSA-2026-00629 (run-create team check), all fixed and none of them this.
```
```
searched: the vendor's own test for the PATCH route
where: mattermost-plugin-playbooks, TestPatchPlaybook
when: 2026-12-09
returned: it exercises the non-member case only against a private playbook; the public-playbook-with-the-lock-on case was never tested, which is why the handler was missed rather than evidence that the behaviour is intended.
```
```
searched: every released version and master for the PATCH handler's permission check and its read of the lock
where: mattermost-plugin-playbooks tags v2.12.0, v2.12.1, v2.12.2, v2.13.0-rc1 and master b06e204b (3 Dec 2026)
when: 2026-12-03
returned: PlaybookManageProperties on all five and no read of the lock; PlaybookManageProperties itself is unchanged in master. An unmerged development branch (cursor/rest-migrate-playbook-patch-dc38, 092f4bc0) rewrites the endpoint to check PlaybookEdit, but it is on no tag and not in master.
```
```
searched: this estate's own closure rows against this candidate
where: submissions/OUTCOMES.md, O-16 and O-17
when: 2026-12-09
returned: neither bears: both are reads of content the caller should not see, where this is a write to three configuration fields through PATCH under admin_only_edit.
```
```
searched: master re-read of the PATCH handler and the permission functions before filing
where: raw.githubusercontent.com mattermost/mattermost-plugin-playbooks master: server/api/playbooks.go and server/app/permissions_service.go
when: 2026-12-11
returned: patchPlaybook (line 447) still calls PlaybookManageProperties (line 458), while updatePlaybook calls PlaybookModifyWithFixes (line 390) and the property-field handlers call PlaybookEdit (1275, 1372, 1442). Still unfixed in master on 2026-12-11.
```

## Verdict

Verdict: clear. Not a duplicate of anything published, and not fixed: the 2026-12-11 master re-read shows the PATCH handler still on PlaybookManageProperties while PUT on the same route reads the lock. File it at P4, CVSS 4.3, as an incomplete fix of CF-9.

**What the pass added.** One source: the live master re-read on 2026-12-11, which moves the last code evidence from 3 Dec 2026 to today and keeps the verdict where the original left it.
