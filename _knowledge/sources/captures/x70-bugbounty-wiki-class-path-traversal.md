# X70 - bugbounty.wiki class page, path-traversal: disclosed reports and how many carried a public bounty
fetched 2026-12-08 by the class-knowledge lane from https://bugbounty.wiki/class/path-traversal

[1] Path traversal: how it works, what to try, and real reports | bugbounty.wiki — bugbounty.wiki
https://bugbounty.wiki/class/path-traversal

Path traversal: how it works, what to try, and real reports | bugbounty.wiki

# Path traversal and file inclusion

Input that builds a file path escapes the intended folder, reading or writing files the application should never touch.

 disclosed reports 

 with a public bounty 

86

 median public bounty 

$1,500

 highest public bounty 

$112k

## How it works

Full lesson

The pattern behind every report in this class.

Path traversal and file inclusion are the same underlying mistake seen from two angles: a program takes a path or filename from the user and uses it in a file operation without confirming the result stays inside the directory it meant to use. Traversal is the read, write or delete of a file outside that directory; inclusion is the loading of a local file into the running code, often a template, language file or plugin. The evidence covers 1809 reports, 1565 with summaries and 86 paid, so this is a large, well-trodden class rather than a niche one.

Programs care because the consequences are rarely limited to one file. The same flaw turns up in download endpoints, archive extraction, upload handlers, deletion and cleanup routines, and template resolution, and hunters repeatedly chained it to credential disclosure, code execution and full compromise. Reports show traversal reaching runtime logs and configuration files holding plain text credentials and cloud keys, and archive writes landing in startup or autorun locations.

It is most often found wherever a filename or path parameter exists: enterprise download and file-serving actions, AI and ML tooling endpoints for file read, write and delete, Node.js static file servers, VPN portals, SCADA and industrial software, WordPress plugins, and archive extraction for zip, tar, CAB and EPUB. The common thread is a feature that was built to handle files and trusted its input.

The concept is simple. A feature needs a file, so it takes a name or path from the request and joins it onto a base directory. If the input contains parent-directory segments, an absolute path, or a link that points elsewhere, the joined result resolves outside the base. The program then reads, writes, deletes or includes whatever the resolved path names. Nothing exotic is required; the flaw is the absence of a check after resolution.

## Things to try

All 1,547

Each line worked in a disclosed report. Test only what a program's scope allows.

### Download and file-read endpoints 220

- Send a request to a file-handling endpoint with a path that climbs out of the intended directory and check whether the server returns a file listing or file contents instead of an error.
- Test a web application's file parameters with relative path traversal sequences to read files outside the intended directory.
- Request a traversal path from a file-serving endpoint and check whether the system password file comes back.
- As an authenticated user, send a traversal path to the ColdFusion application server endpoint to disclose or delete sensitive files.

### File write, copy and delete operations 190

- Use a configuration export or save method with a traversal path to write files to arbitrary locations.
- Send a traversal path to a network config save method and check whether arbitrary files can be overwritten.
- Send a traversal path to a static config save method and check whether files can be written and code executed.
- Craft a source path using forward slashes in an auto-update flow and check whether a file is written outside the temporary installer folder.

### Desktop and mobile applications 177

- Build an archive whose entry names contain traversal sequences or absolute paths and open it in the desktop application to see whether files land outside the extraction folder.
- Craft a ZIP whose entry names contain parent-directory segments and open it in a desktop archive viewer to see whether files land outside the extraction folder.
- Package a project as a ZIP with an entry containing traversal sequences, open it in the desktop tool, and check whether a configuration file is written to the user's home directory.
- Restore a crafted backup file in a mobile books app and check whether protected system files can be modified.

### Encoding and sanitiser bypasses 108

- Bypass the archive path filter using double URL encoding in entry names and check whether the filter still catches it.
- Submit an archive with backslash traversal sequences to a package validator that only blocks forward slashes and check for writes outside the directory.
- Send percent-encoded traversal sequences to a loader that checks the path before decoding it.
- Try a file extension with a trailing space to slip past an extension blocklist.

### Archive extraction and zip-slip 104

- Upload or submit an archive containing entries with traversal sequences or symlinks and check whether files are written outside the extraction directory.
- Upload or supply a ZIP or TAR archive whose entry names contain parent-directory segments and check whether files land outside the extraction directory.
- Open a crafted archive whose entry paths traverse out of the extraction folder and check for writes to startup or system directories.
- Upload an archive whose entry names contain parent-directory segments and check whether files land outside the extraction folder.

## Bypasses and variations

- Bypass the existing authentication mechanism before reaching the traversal method.
- Symbolic and hard links inside archives were used to write outside the extraction directory.
- Craft an entry name that begins with the destination directory name so a prefix check without a trailing slash passes and the file lands in a sibling directory.
- Only some path parameters were sanitised, so the unsanitised working-directory parameter was the way around the filter.
- Use double URL encoding to bypass path filtering.
- Prefix a path with a trusted directory and then use parent-directory segments to reach an untrusted location, defeating a raw string prefix check.

## Typical fixes

- Resolve the final path and confirm it stays inside the intended directory before any read, write or delete.
- Reject archive entries whose names contain traversal sequences or absolute paths before extraction.
- Detect symlink entries correctly and check the resolved target stays inside the extraction directory before writing or deleting.
- Validate that each archive entry path resolves inside the intended extraction directory before writing.
- Use an allow-list of permitted modules or files instead of passing request values into includes.
- Improve handling and validation of symbolic links before file operations and during restore.

## Tips for beginners

- Start with features that obviously handle files: download endpoints taking a filename or path parameter, upload and import handlers, archive extraction, deletion and cleanup routines, and template or language resolution. These are where the evidence concentrates, and a single parameter is often enough to begin.
- Change one parameter at a time from a normal filename to a traversal sequence and compare status, content type and body against the normal request. A response that returns a file listing or file contents instead of an error is the signal. Then request a known sensitive file to confirm the traversal reaches outside the intended folder.
- For archive features, upload or submit an archive whose entry names contain parent-directory segments or symlinks and check whether files are written outside the extraction directory. Test absolute entry names as well as relative traversal, since some tools reject only one. A symlink entry pointing outside the destination is worth trying separately.
- Do not stop at reading a harmless file. Read configuration files and runtime logs and look for database credentials, signing keys, admin credentials or cloud access keys, then show what those credentials unlock. Reports show plain text credentials in logs leading to admin panel access, and pre-authentication reads leading to the credential database and login.
- After confirming traversal, look for a chain to code execution: writing to web-accessible directories, overwriting configuration, or planting a file in a startup or autorun location. A write that lands in a scheduled task or cron drop-in is a much stronger finding than a read, and the evidence supports both.
- Try the bypasses rather than giving up at the first rejection. Use backslashes on Windows-hosted targets, double encoding, nested sequences that survive a strip, an absolute path when traversal is blocked, or a path supplied as a buffer. Compare how the server normalises each form.

## Start here: a reading path

Open the path

Clear reports in order, easiest first.

1. 1

Lansweeper lansweeper TicketTemplateActions.aspx GetTemplateAttachment directory traversal vulnerability

A directory traversal vulnerability in the GetTemplateAttachment function of Lansweeper allows an authenticated attacker to read arbitrary files on the server by manipulating the fileuid parameter. An attacker could read sensitive files such as web.config, potentially leading to further compromise.

Beginner
2. 2

Finding and fixing an arbitrary file-read vulnerability in GitIngest (**CVE-2024–56074)**

The application did not validate symbolic links, allowing them to point outside the cloned repository and expose arbitrary files.

Beginner
3. 3

Authenticated Arbitrary File Download (Path Traversal)

The application concatenated user-controlled input directly into a file path without sanitising it, allowing directory traversal.

Beginner
4. 4

WWBN AVideo image404Raw.php information disclosure vulnerability

The image404Raw.php script in AVideo takes an attacker-controlled image parameter and uses it to read and serve any file on the server. An attacker can read sensitive files such as videos/configuration.php, which contains the salt used for encryption, potentially leading to administrator privileges.

Beginner
5. 5

GHSL-2023-054: Unauthenticated arbitrary file read in Jenkins plugin 3.0.12 - CVE-2023-35147

The plugin takes the file name directly from the request path and appends it to a directory path without validating or sanitising it, allowing path traversal.

Beginner
6. 6

[crud-file-server] Path Traversal allows to read arbitrary file from the server

The condition checking for '..' uses url.indexOf('..').length, which is always false because indexOf returns a number without a length property, so the removal code never executes.

Beginner
7. 7

GHSL-2023-192_GHSL-2023-194: Several vulnerabilities in bazarr - CVE-2023-50264, CVE-2023-50265, CVE-2023-50266

Bazarr had two endpoints that took a user-supplied filename and passed it to send_file without validation, allowing unauthenticated arbitrary file reads. A third endpoint took a user-supplied protocol and URL and made a server-side request, allowing blind SSRF to internal and external resources.

Beginner
8. 8

Arris / Arris-variant DSL/Fiber router critical vulnerability exposure

The server opens the requested file using a pointer that skips the first character of the path, and it does not confine paths to the web root before opening them.

Beginner

## Guides and techniques

The best explainers, cheat sheets and technique posts on Path traversal, from around the web.

- YC ![](https://bugbounty.wiki/logos/yeswehack.com.webp) 

Python pitfalls: Turning developer mistakes into vulnerabilities

Details exploitable Python pitfalls in os.path.join, urljoin and class pollution, with payloads leading to traversal and RCE.

 Technique yeswehack.com 27 Feb 
- YC ![](https://bugbounty.wiki/logos/yeswehack.com.webp) 

Beyond ‘../../’ - a practical guide to path traversal and arbitrary file read attacks

Practical walkthrough of path traversal and arbitrary file read, including filter bypasses, valuable file targets and chaining with SSRF.

 Explainer yeswehack.com 15 May 2025 
- BO ![](https://bugbounty.wiki/logos/blog.oversecured.com.webp) 

Android security checklist: theft of arbitrary files

Oversecured checklist explaining how Android apps leak arbitrary files and how to test for it.

 Methodology blog.oversecured.com 
- MC ![](https://bugbounty.wiki/logos/matanber.com.webp) 

Bypassing WAFs to Exploit CSPT Using Encoding Levels

Details client side path traversal and how encoding levels can be abused to bypass WAFs when chaining gadgets.

 Technique matanber.com 10 May 2024 
- MC ![](https://bugbounty.wiki/logos/medium.com.webp) 

LFI to RCE: Mastering the Step-by-Step Path from File Inclusion to Full Shell Access

Walks through escalating a local file inclusion flaw into remote code execution using log poisoning and wrappers.

 Technique medium.com 9 Nov 2025 

## Highest paid

The biggest public bounties for Path traversal.

- ME ![](https://bugbounty.wiki/logos/meta.com.webp) 

Remote code execution though vulnerability in Facebook Messenger for Windows (June 2024)

 Meta Write-up 2 Sep 2025 

$111,750 
- GI ![](https://bugbounty.wiki/logos/gitlab.com.webp) 

Arbitrary file read via the bulk imports UploadsPipeline

 Critical GitLab HackerOne 21 Mar 2022 

$29,000 
- GI ![](https://bugbounty.wiki/logos/gitlab.com.webp) 

Arbitrary file read via the UploadsRewriter when moving and issue

 Critical GitLab HackerOne 27 Apr 2020 

$20,000 
- WU ![](https://bugbounty.wiki/logos/robertchen.cc.webp) 

5 RCEs in npm for $15,000

 Write-up 

$15,000 
- GO ![](https://bugbounty.wiki/logos/google.com.webp) 

research

 Google Write-up 

$13,337 
- GI ![](https://bugbounty.wiki/logos/gitlab.com.webp) 

Path traversal in Nuget Package Registry

 High GitLab HackerOne 7 Jun 2022 

$12,000 
- GI ![](https://bugbounty.wiki/logos/gitlab.com.webp) 

Path traversal, to RCE

 High GitLab HackerOne 7 Jun 2022 

$12,000 
- AT ![](https://bugbounty.wiki/logos/atlassian.com.webp) 

Analysis of CVE-2019-14994 - Jira Service Desk Path Traversal leads to Massive Information Disclosure

 Atlassian Write-up 26 Sep 2019 

$11,000 

## Newest reports

## Techniques

- Client-side path traversal (CSPT) 41

Reports disclosed per year Peak 2026: 348

2001 2026

Reports disclosed per year

| 2001 | 19 |
| --- | --- |
| 2006 | 1 |
| 2011 | 5 |
| 2012 | 1 |
| 2013 | 3 |
| 2014 | 8 |
| 2015 | 12 |
| 2016 | 19 |
| 2017 | 33 |
| 2018 | 78 |
| 2019 | 74 |
| 2020 | 156 |
| 2021 | 126 |
| 2022 | 99 |
| 2023 | 171 |
| 2024 | 211 |
| 2025 | 256 |
| 2026 | 348 |

- ZD ![](https://bugbounty.wiki/logos/zerodayinitiative.com.webp) Zero Day Initiative 516
- MI ![](https://bugbounty.wiki/logos/microsoft.com.webp) Microsoft 84
- NJ ![](https://bugbounty.wiki/logos/nodejs.org.webp) Node.js third-party modules 67
- CT ![](https://bugbounty.wiki/logos/talosintelligence.com.webp) Cisco Talos 56
- US ![](https://bugbounty.wiki/logos/defense.gov.webp) U.S. Dept Of Defense 53
- GS GitHub Security Lab 48
- AP ![](https://bugbounty.wiki/logos/apple.com.webp) Apple 37
- GC ![](https://bugbounty.wiki/logos/chrome.google.com.webp) Google Chrome 32
- GI ![](https://bugbounty.wiki/logos/gitlab.com.webp) GitLab 32
- CU ![](https://bugbounty.wiki/logos/curl.se.webp) curl 22
