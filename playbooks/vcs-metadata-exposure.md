---
name: vcs-metadata-exposure
description: Use when a version-control metadata directory answers at the web root - /.git/HEAD, /.svn/entries, /.hg/requires - and the question is whether the repository reconstructs into source, and what in that source is worth having. The finding is the source and the secrets in it, not the directory being there.
triggers: [.git, git exposure, source disclosure, .svn, dot git, git-dumper, commit history, exposed repository, HEAD ref]
class: [axis gap: information disclosure; CWE-538 nearest]
owner: AT-06 class knowledge
used-by: web-front, api
feeds: [playbooks/env-and-config-exposure.md, playbooks/secret-scanning.md, playbooks/recon-js-and-params.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/api-contract-first.md]
---

# vcs-metadata-exposure

The repository directory is the most complete description of an application that exists: every file, every past version of
every file, the config that was committed by mistake, and the commit messages that say what was about to ship. It is also a
directory whose name begins with a dot, which is why it ends up in a document root after a "git clone into the web folder"
deploy. This file is about turning that into source, and then into the two things that pay.

## WHEN TO USE

- The deploy is a clone or a pull into the document root: shared hosting, a VPS with a git-based deploy, a container image
  built by copying the working tree.
- The server has no rule for dot directories, which is the default for most static file handlers and for nginx without a
  `location ~ /\.` block.
- A directory listing, an error page, a source map's file list, or a backup archive has already named the repository. Those
  are leads into this class and this file is where the lead becomes a request.
- You have found `/.git/config` answering but `/.git/objects/` refusing, which is a half-exposure and still a finding.

## THE PRIMITIVE

Git's data model is a directory of files, and the protocol that serves it over HTTP is static files. There is no
authentication to bypass and no logic to bend: `/.git/HEAD` is a text file containing `ref: refs/heads/main`, `/.git/config`
is an ini file, loose objects are zlib files at `/.git/objects/<two hex>/<thirty-eight hex>`, and a packfile plus its index
is the whole history. A dumper reads those files in order and rebuilds the working tree.

The measurement that separates this class from every soft 404 is the **body shape**: git answers in git's own text, and a
catch-all router answers with HTML. The second measurement is completeness: `HEAD` alone proves the directory is served;
the object database proves the source can be reconstructed; `config` alone can carry credentials in a remote URL even when
the objects are refused.

## THE REAL CASE

**HackerOne #765825, U.S. Department of Defense, reported by al-madjus, submitted 2019-12-29.** The report: "I found a
`.git` repository on https://███████.mil/.git which discloses an API password for Yubikey on 2 different domains, together
with full source code." The mechanism is stated in one sentence: "Fetching the git repository and decompressing the objects
results in the ability to read the source code of the server, which includes an API password for the Yubikey hardware
authentication software." The reporter also recorded that the repository was recent, which is the liveness question, and
that the same server disclosed `info.php`. On impact the report is unusually careful: "The API however does not appear to be
functional on the main domain, but since the repository is very recent, I cannot be certain that it'll stay non-functional."
Read at https://hackerone.com/reports/765825

That sentence is the standard this file asks for. The password was found, its use was not demonstrated, and the report says
so instead of inventing a consequence - and it still stands, because the source code and a recent commit history are the
finding on their own. The second lesson is the `info.php` aside: one exposed artefact on a host is a lead for the others,
and the lane that stops at the first one leaves the rest.

## THE TEST

**Before the first request, consult what already exists.** Two questions. Is the host in scope for source disclosure - some
programmes exclude it explicitly, and a DoD asset and a commercial storefront do not read the same way. And has this host
already been probed: read the programme's do-not-redo list and the run register, because `.git` probes are cheap and get
repeated.

1. **Two requests, then stop and read the bodies.** `GET /.git/HEAD` and `GET /.git/config`. HEAD answering with a ref line
   is the directory being served; config answering is the repository's own settings. Record the body's first line and the
   content type for each. Do not sweep the object paths yet.
2. **The control, before any of it counts.** Request `/.git-zqx7/HEAD` and `/.git/zqx7-nothing` in the same directory. Both
   must refuse for the first two responses to mean anything. A 200 with the application's HTML on the impossible path is the
   catch-all, and the real path's 200 is then the same page.
3. **Reconstruct, or prove you cannot.** Where HEAD answers, the object database is the next question: a loose object
   (`/.git/objects/<2>/<38>`) and `/.git/refs/heads/` decide whether the tree is recoverable. Use a dumper rather than
   manual object fetching, and record the commit hash it lands on, the number of files it recovered, and the newest commit
   date. Where the objects refuse and only `config` answers, record the half you have and read the remote URL - a credential
   in `https://user:token@host/...` is a finding with no source code at all.
4. **Read the recovered tree for the two things that pay.** Credentials: committed `.env`, config, test fixtures, CI files,
   hard-coded keys, and the same in the history where a secret was removed in a later commit and is therefore still present.
   Unreachable surface: admin routes, staging and internal hostnames, feature flags, the API base URLs that are not the
   public one. Both are written as file paths in the artifact, never as file contents.
5. **Liveness, in the two allowed forms.** The newest commit date says whether the repository is maintained, and that is a
   fact the report states. Whether a credential in it is live belongs to `playbooks/secret-scanning.md`, and this file takes
   that file's answer rather than restating the proof.
6. **The sibling artefacts.** The same deploy leaves `.svn/`, `.hg/`, `.DS_Store`, `.idea/`, `.vscode/` and an `info.php`
   beside the repository. One request each, recorded in the same table, because the first finding on a host predicts the rest.

**Three outcomes, and the skill uses these three words.** **Closed** means the object database reconstructed into source, or
`config` answered with a credential in it, with the control refusing. **Clean negative** means HEAD and config both refused,
or the catch-all answered the impossible path too. **Unmeasured, blocker named** means the requests never reached a decision -
an edge refusing dot paths at the CDN, a WAF rule on the path shape, a redirect loop - and the blocker is named.

**Artifact the attempt carries.** The two responses' first lines and content types, the impossible-path control's response,
the commit hash and file count if the tree was recovered, the newest commit date, the file paths that carry credentials or
unreachable surface, and the liveness result in the two allowed forms.

**Stop condition.** One repository, one reconstruction, one reading of its config. No publication of the recovered source, no
use of any credential in it, and no second host's repository in the same attempt.

## THE CONTROL

- **The impossible sibling path.** `/.git-zqx7/HEAD` and a made-up object name. Without them, a catch-all router produces a
  page of 200s that look exactly like a served repository.
- **`/.git/HEAD` answering while `/.git/objects/` refuses.** A real and common shape: a deny rule on the object directory or
  on large files. The finding is then the config or nothing, and the artifact says which.
- **An empty repository.** HEAD answering with a ref that no object backs is a repository with no commits on this host - a
  deploy artefact, not a disclosure. Check `/.git/refs/heads/` before writing the row.
- **A 403 with a server-generated body.** The rule exists and works; do not vary case or encoding to defeat it.

## FALSE POSITIVES

- **A 200 on `/.git/HEAD` whose body is the site's HTML.** The catch-all, and the most common error in this class.
- **A repository that is public on purpose**: an open-source project's own site. Read what the host is before writing that
  its source leaked.
- **A `.gitignore` or `.gitattributes` served as a static file.** Not the repository, and not a finding on its own.
- **Recovered source with no credential and no unreachable route.** It is a disclosure with a low payout; write it as one and
  say what it does not contain.
- **A credential in the history that the record cannot prove live.** Still a finding, still written as unproven.
- **A repository from a staging host outside scope.** The host's scope decides, not the repository's contents.

## WHAT IT PAYS

Full source is the reconnaissance a lane would otherwise spend days on: the routes that are not linked, the parameters that
are not documented, the internal hostnames, the feature flags, and the exact framework version. Credentials in config or in
history pay on the ladder in `playbooks/env-and-config-exposure.md`. On an estate whose front door is a closed API, the
recovered source is what tells you which of its routes exist at all, which is worth more than the source itself.

## BENCHMARK

Accepted:

- The responses and the impossible-path control as a pair.
- The commit hash, the file count, the newest commit date.
- The paths that carry credentials or unreachable surface, named as paths.
- The liveness statement for the repository and, separately, for any credential.

Rejected:

- A 200 with an HTML body, filed as an exposed repository.
- The recovered source attached to the report.
- A credential pasted in full, or used to prove it works.
- "Source code disclosure" with no path named and no consequence.
- A repository on a host the programme excludes, filed because the directory was there.

## SOURCES

- [S1] https://hackerone.com/reports/765825 - the case this file is modelled on: `.git` at the web root, objects
  decompressed into source, a Yubikey API password in the tree, the recent-commit observation, and the honest statement that
  the password's use was not demonstrated.
- [S2] https://hackerone.com/reports/148068 - Slack's disclosed report on git files served from a QA server, cited for the
  variant where the repository is not at the apex but on a host that was never meant to be public. Read for the shape; the
  case above is the spine because its record states the mechanism.
- [I] Candidate surfaces on this estate, read 2026-12-10: the storefront, media and pharmacy answers are three separate
  document roots (`programmes/superdrug/SYSTEM-MAP.md` rows E12 and the host table), and no `.git` probe has been recorded
  against any of them, so this class is unmeasured here rather than clean.
