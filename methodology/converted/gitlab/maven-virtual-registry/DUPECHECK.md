# DUPECHECK (converted to block form, 2026-12-11)

Converted from the prose check of the same candidate (`dc_5.md`). Every field is copied from that file; nothing was re-searched. Rows that carried no date use the file's own screening date (2026-12-05).

## Record

```
searched: reassembled: 310,972 bytes, sha256 `c661deb4d39d514792b597223ad23a80d90a1a9f316b986b07f19d9442b08a73`, matching the documented value. 171 files, read in full by grep
where: 19.5.5 to 19.5.6 release diff held in `notes/` (4 parts)
when: 2026-12-05
returned: A **Security (34 changes)** section. None of the 34 is this behaviour. No line in the diff contains "maven".
```
```
searched: every record whose title or summary names the virtual registry or the package registry
where: GitLab CVE records naming the virtual registry, 18.2 to 19.5.6 (CVE aggregators: cve.now, OpenCVE, NVD records reached by search)
when: 2026-12-05
returned: **One** record: CVE-2026-112203, "cache poisoning in Maven virtual registry", CVSS 5.9, fixed in 19.3.9 / 19.4.8 / 19.5.6. It is the 19.5.6 diff change that deletes the `Connection` header before the upload (`workhorse/internal/dependencyproxy/dependencyproxy.go`, test `TestUploadConfigHeadersNotOverriddenByDependency`), published as "Stop dependency headers overriding upload headers".
```
```
searched: titles and summaries
where: Same sweep, package-registry authorization
when: 2026-12-05
returned: One more: CVE-2026-16545, "authorization bypass exposes metadata in package registry", CVSS 5.3, unauthenticated, fixed in the same releases.
```
```
searched: Pulling through the Maven virtual registry required: (1) be an administrator, or (2) be a direct member of the top-level group (Guest), or (3) be a direct member of one of the included projects. The issue's purpose: remove (3).
where: #580977 "Maven virtual registry: refine access requirements" (closed; created ~Jan 2026)
when: 2026-12-05
returned: This is the **who may pull** question, and it was answered: project membership was removed as a pull path, top-level group membership kept. It does not address whether a local upstream may target a different top-level group.
```
```
searched: States that "a direct member of one of the projects included in the top-level group" was removed **in 18.9 as part of a security fix** (#580977), and that the docs had not been updated.
where: !230664 "Update virtual registry docs to reflect 18.9 access requirements"
when: 2026-12-05
returned: Documentation of the same change. No statement about cross-group local upstreams.
```
```
searched: Where
where: public web search (queries as written)
when: 2026-12-05
returned: What it says
```
```
searched: `findings/maven-virtual-registry/` (this folder)
where: public web search (queries as written)
when: 2026-12-05
returned: live-verified on gitlab.com 2026-12-03, report drafted, never filed
```
```
searched: `notes/source-read/LEADS.md`, entry `L2`
where: public web search (queries as written)
when: 2026-12-05
returned: the same finding, source-proven by the variant lane on 2026-12-03 at 19:08; the earliest record of it
```

## Verdict

Verdict: clear. original wording: no duplicate of a published report, no variant, not fixed in an advisory (CVE-2026-112203 is a different root cause), not in the tracker.
