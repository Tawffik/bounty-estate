---
name: backup-archive-exposure
description: Use when a deployment or backup artefact sits inside the web root - site.zip, backup.sql, public_html.tar.gz, wp-config.php.bak, db.sql.gz - and the question is whether it downloads, what is inside it, and which file inside it opens something. The finding is the config inside the archive.
triggers: [backup file, site.zip, backup.sql, database dump, tar.gz, wp-config.php.bak, public_html, archive download, migration copy]
class: [axis gap: information disclosure; CWE-538 nearest]
owner: AT-06 class knowledge
used-by: web-front, api
feeds: [playbooks/env-and-config-exposure.md, playbooks/vcs-metadata-exposure.md, playbooks/secret-scanning.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/env-and-config-exposure.md]
---

# backup-archive-exposure

Somebody needed a copy. A migration, a host move, a "send me the site", a plugin update done by hand - so a zip or a dump
was made in a hurry, dropped in the web root, and never removed. The server serves it, because it is a file in the document
root and the server decides by path. This file is the procedure that turns that into the one finding worth filing: the config
inside the archive.

## WHEN TO USE

- A directory listing, a robots entry, a source map's file list, an error page, or an archive.org capture names a file whose
  name says backup, dump, copy, old, or a domain name.
- The host has a `public_html`, `www`, `htdocs` or `httpdocs` directory, which is the shape of shared and cPanel hosting where
  "zip it and put it there" is a normal deploy step.
- The stack is WordPress, PrestaShop, Magento or another application whose config file is a PHP file with credentials in it,
  because a `.bak`, `.old`, `.orig`, `~` or `.swp` copy of that file is plain text to the server rather than executed code.
- A `.sql`, `.sql.gz` or `.dump` file answers, which is the database itself rather than a copy of the files.

## THE PRIMITIVE

A backup is a copy of the thing that must not be public, and the copy does not inherit any of the controls on the original:
`wp-config.php` is protected by being executed, and `wp-config.php.bak` is protected by nothing at all. The server's rule set
is written against the application's file types, so the archive's extension (`.zip`, `.sql`, `.gz`, `.tar`, `.bak`, `~`) is
usually a type nobody wrote a rule for.

The second half is what the archive contains, and it is predictable: the config file, the database credentials, the
authentication keys and salts, the API secrets, and the application's own source. That is why this file defers to
`playbooks/env-and-config-exposure.md` for the classification of what the config opens - the archive is the delivery
mechanism, the config is the finding.

## THE REAL CASE

**HackerOne #3066548, Mars, reported by xgoon, submitted 2025-03-29, disclosed 2026-02-24.** Mars's own summary: "A
security researcher discovered a publicly accessible directory containing sensitive WordPress configuration files, including
database credentials, authentication keys, and API secrets. The vulnerability allowed unauthorized access to critical system
information through a downloadable zip file. The exposure posed significant risks including potential database compromise and
source code disclosure." HackerOne triage moved the severity from high to medium (5.7), the programme changed the report's
scope, the fix was retested, and the report was disclosed eleven months later. Read at
https://hackerone.com/reports/3066548

The record is short and that is the point: a listing, a zip, a config, credentials, keys and secrets. No clever request, no
chain. The severity is medium because the impact was argued as potential rather than shown - and the sentence that carries it
is Mars's own, "including database credentials, authentication keys, and API secrets". A lane writing this class should aim
for exactly that sentence with its own host and its own file names, and should say plainly whether the credentials inside
were proven live.

## THE TEST

**Before the first request, consult what already exists.** Read the programme's scope for archive and dump paths, and read
the estate's own map for which origin holds the document root. On this estate media is served from its own origin
(`media.superdrug.com`) and the message centre serves attachments from the account host [I,
`programmes/superdrug/SYSTEM-MAP.md` rows E12 and D17, read 2026-12-10], so an archive found on one says nothing about the
others and the report has to name the origin it came from.

1. **Follow the lead, do not sweep.** The names this class needs are the ones something already told you about: the listing
   entry, the map's file list, the error page's path, the archive's own name pattern. Write the candidate list into the
   artifact before the first request, with the lead that produced each name.
2. **The convention set, small and fixed.** Where the lead is a directory rather than a name, request the conventions the
   host's deploy pattern produces, one per request: `site.zip`, `backup.zip`, `www.zip`, `public_html.zip`, `<domain>.zip`,
   `<domain>.tar.gz`, `db.sql`, `dump.sql`, `backup.sql.gz`, `wp-config.php.bak`, `wp-config.php.old`, `wp-config.php~`,
   `.DS_Store`. Cap it there and record the list.
3. **The control, before any download counts.** Request a made-up archive name in the same directory (`zqx7-nothing.zip`,
   `backup-zqx7.sql`) and confirm it refuses. Then check the real name's **content type and first bytes**, not its status: a
   200 with an HTML body is the catch-all again, and `PK` for zip, `\x1f\x8b` for gzip, or `--` for a plain SQL dump is the
   archive answering.
4. **Size before bytes.** `HEAD` the URL and read `Content-Length` before pulling anything. A dump of a production database
   can be gigabytes, and pulling it is a bandwidth event on someone else's bill. If the size is beyond what the programme's
   rules allow or what the finding needs, record the size and the content type and write the row as "archive present, not
   downloaded", which is still a finding and is the honest one.
5. **List, do not extract.** For a zip, `unzip -l` gives the file list without writing anything; for a tar, `tar -tzf`. The
   artifact carries the file list's shape - the config file's name, whether a `.sql` is inside, the source tree's top-level
   directories - not the contents of the config.
6. **One file inside, classified.** Open the config inside the archive once, record its key names with values masked, and
   classify them by what they open, exactly as `playbooks/env-and-config-exposure.md` step 4 does. Liveness follows that
   file's step 5, and a credential inside an archive is not more proven because it was in a zip.

**Three outcomes, and the skill uses these three words.** **Closed** means an archive downloaded or listed, with the
impossible-name control refusing and the config inside classified. **Clean negative** means the conventions refused and the
impossible name refused with them. **Unmeasured, blocker named** means the archive answered but was not downloaded under the
size or scope rules, or the origin refused the path shape at the edge - and the blocker is written down with the size and the
content type you did measure.

**Artifact the attempt carries.** The lead that produced each name, the response's content type and first bytes per
candidate, the impossible-name control, the archive's size and its file list shape, and the config's key names masked with
one line each on what they open.

**Stop condition.** One archive, one file list, one config read and masked. No database import, no extraction of the tree
into a working directory, and no second archive on the same host in the same attempt.

## THE CONTROL

- **The impossible archive name.** Same directory, same request shape. A catch-all answers it and voids the whole table.
- **The magic bytes.** `PK`, `\x1f\x8b`, `--` and a plain-text `<?php` are the archive answering; HTML is the router
  answering. Status alone is not a measurement here.
- **The executed original.** `wp-config.php` answering as an empty page while `wp-config.php.bak` downloads is the pair that
  proves the backup is the finding and not the config route.
- **A 403 on the archive and 200 on its directory.** The deny rule is working on one path; record the positive answer.

## FALSE POSITIVES

- **A 200 on `backup.zip` whose body is the application's HTML.** The catch-all, and it is the error that fills this class
  with noise.
- **A documented public download**: a plugin's release zip, a theme, a sample dataset the site publishes. Read what the file
  is for before writing that it leaked.
- **An archive that is empty or contains only static assets.** The file list is the measurement; say what it held.
- **A `.bak` of a file with no secrets in it.** A finding about hygiene, not about access, and it pays accordingly.
- **An archive behind authentication.** The control is working; the finding needs the body reaching a caller who should not
  have it.
- **A dump whose only content is public catalogue data.** Name what is in it; a product list is not a breach.

## WHAT IT PAYS

The config inside the archive is the ladder in `playbooks/env-and-config-exposure.md`: database credentials reach the
customer records, authentication keys and salts forge sessions on the WordPress install, mail credentials send as the brand.
A database dump is the data itself, which is the highest payout in this family and the one that most needs the scope rules
read first, because the file you would be downloading is other people's personal data. That is also why step 4 exists: the
size check is not politeness, it is the line between measuring an exposure and taking a copy of a database.

## BENCHMARK

Accepted:

- The lead, the name, the content type and the magic bytes, with the impossible-name control.
- The archive's size and its file list shape.
- The config's key names masked, with what each opens.
- The liveness statement in the two allowed forms.
- "Archive present, not downloaded" with the size and the reason, where the size rules stopped the download.

Rejected:

- A 200 with an HTML body, filed as an exposed backup.
- The archive or the dump attached to the report, or a copy of the database kept.
- A credential value pasted in.
- A release zip that the site publishes on purpose.
- "Backup file exposed" with no file list and no config named.

## SOURCES

- [S1] https://hackerone.com/reports/3066548 - the case this file is modelled on: a listing, a downloadable zip, WordPress
  configuration with database credentials, authentication keys and API secrets, the severity move to medium, and the retest.
- [S2] https://hackerone.com/reports/2784712 - the `.env` served directly, cited here for the sibling shape where the config
  file itself answers rather than an archive containing it. Read in full in `playbooks/env-and-config-exposure.md`.
- [I] Candidate surfaces on this estate, read 2026-12-10: media answers from its own origin and the message centre serves
  attachments from the account host (`programmes/superdrug/SYSTEM-MAP.md` rows E12, D17). No archive probe has been recorded
  against either, so this class is unmeasured here.
