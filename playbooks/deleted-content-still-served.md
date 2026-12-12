---
name: deleted-content-still-served
description: Use when a user deletes or removes something and the thing keeps answering - the file, the message, the profile field, the export - and the question is whether the deletion reached the bytes or only the view. The finding is the content arriving after the owner removed it.
triggers: [deleted file still accessible, soft delete, removed attachment still downloadable, deleted account data remains, deleted message retrievable, removed from view but not from storage, purge not applied]
class: [axis gap: information disclosure; CWE-212 nearest]
owner: AT-06 class knowledge
used-by: web-front, api
feeds: [playbooks/unauthenticated-asset-url.md, playbooks/backup-archive-exposure.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/upload-metadata-exposure.md]
---

# deleted-content-still-served

Deletion in most applications is a row update: a flag, a timestamp, a filter on the list query. The bytes stay where they
were, and whatever served them before keeps serving them, because the serving path never read the flag. The user believes
the content is gone; the URL disagrees.

## WHEN TO USE

- A feature lets a user remove something they uploaded or wrote: a portfolio file, a profile photo, a message, a draft, a
  support attachment, an export.
- You already hold the URL from before the deletion, in a second tab or in your own notes.
- The deletion is described in the UI as permanent, immediate, or "removed from our servers" - read the exact words, because
  they are the claim the finding tests.
- The account itself was deleted or deactivated and the content it created is still reachable.
- The object is scoped to a team or a workspace and the deletion is what should have revoked the other members' access.

## THE PRIMITIVE

The primitive is **two states that the application treats as one**: the object as the view sees it, and the object as the
storage holds it. Deleting flips the view. Nothing in the serving path necessarily consults the view, so the bytes keep
their old address and their old answer.

Two consequences shape the test. First, the observation needs a *before*: the URL has to be captured while the object
legitimately exists, which means the test is two steps separated by the deletion, not one. Second, the finding's meaning
depends on who is still able to read it - only the deleting user, another member of the same team, any authenticated user,
or anyone at all - and those are four different reports. The fourth is the one worth writing.

## THE REAL CASE

**HackerOne #300179, Mavenlink, submitted 2017-12-23, resolved low, weakness recorded as IDOR, "User uploaded portfolio
files can be accessed by any user even after deleted".** The reporter's steps: sign in as user1, create a portfolio at
`/users/1234567-user1/work_samples/new`, upload a file, then click the file and note that its link is
`https://app.mavenlink.com/attachments/xxxxxxxx` where the id is eight digits. Copy the link, open it in a different
browser as user2, and the file is accessible. Then delete the file and the portfolio as user1 - the link still works. His
own summary of the boundary is the part that makes it a report rather than a curiosity: a profile and its portfolio are
visible only to members of the same team, and requesting another user's profile returns "Private Profile", so the
attachment URL is reaching past a boundary the application itself enforces elsewhere. Read at
https://hackerone.com/reports/300179

Three things in that record are the file's spine. The id is **eight digits and numeric**, so the address space is walkable
even without the leak - that is why the record was triaged as IDOR rather than as a plain information disclosure. The
deletion is the second half and the reporter tested it explicitly, which is the step almost every lane skips. And the
impact argument is built on a boundary the application already states out loud ("Private Profile"), which is the strongest
kind of impact sentence available in this class: not "this is bad practice" but "the application promises this is private
and this path does not honour the promise".

## THE TEST

**Read the deletion claim first.** The UI copy, the help centre page, the API documentation and the privacy policy each say
something about what deletion does. Quote the strongest one into the artifact; it is what the report's first paragraph will
rest on.

1. **Capture before you delete.** Upload or create content you own, then record the exact serving URL, the response's
   status, content type and byte length while it is legitimately visible. That measurement is the "before" and without it
   nothing later can be compared.
2. **Delete through the product, the way a user would.** Use the UI, not an API you inferred. Record the confirmation the
   product showed, and the time.
3. **Request the same URL again, in three positions.** As the deleting user in a fresh session; as a second account in the
   same team or workspace; as a second account with no relationship at all. Three requests, three lines. The strongest
   result is the third, and the middle one is what turns a cache artifact into a permission finding.
4. **Check the list as well as the URL.** Reload the page that showed the item. If the item is gone from the list and the
   URL still answers, that pair is the finding in one sentence. If both still show it, the deletion did not happen at all
   and the report is different.
5. **The id control.** Change one digit of the id and request it. A different object answering means the ids are walkable
   and the class is wider than one file; a refusal means the path checks something, and the artifact records what.
6. **Wait, then repeat once.** Some platforms purge on a schedule. Repeat the anonymous request after the product's stated
   window, or after a short interval you write down before starting, and record both timestamps. A URL that answers ten
   minutes after deletion and stops after an hour is a different finding from one that answers the next day, and both are
   different from one that never stops.
7. **Do not go further than the boundary.** One object, one deletion, three positions. Enumerating a platform's deleted
   attachments is not this file's test and is not a thing to do on someone else's data.

**Three outcomes, and the skill uses these three words.** **Closed** means the URL answered after the deletion for a
position that should not have it, with the before-measurement and the id control recorded. **Clean negative** means the
URL returned a failure in every position after deletion, and the artifact names the status it returned and when it was
requested. **Unmeasured, blocker named** means the deletion could not be performed (an admin-only action, a paid tier) or
the URL was purged before the second request, and the blocker is written down.

**Artifact the attempt carries.** The deletion claim quoted from the product or its documentation, the before-measurement,
the deletion's confirmation text and time, the three post-deletion requests with their status, content type and length, the
id control, and the second timestamp if a window was tested.

**Stop condition.** One object you created, deleted once, still answering for one position that should not have it, with
the before-measurement and the id control recorded. No other user's content requested, no enumeration of ids, and no
attempt to recover anything for use.

## THE CONTROL

- **The before-measurement.** The same URL answering while the object is legitimately visible. Without it, a 200 after
  deletion cannot be told apart from a 200 that was always there.
- **The unrelated account.** The position that turns "the link is still valid" into "the deletion did not revoke access".
- **The list-versus-URL pair.** Shows that the deletion took effect in the view and not in the storage, which is the
  finding's mechanism stated as an observation.
- **The id change.** Tells you whether the serving path checks the id's owner or nothing at all.

## FALSE POSITIVES

- **A CDN or browser cache** still holding the response. Use a fresh profile, a cache-busting query that the endpoint
  tolerates, and check the response headers for an age or a cache status.
- **A documented grace period** with a purge on a stated schedule, where the second timestamp falls inside it. The finding
  is the window, not the 200.
- **A "trash" or "archive" feature** where deletion means moving, and the item is recoverable by design. Read the product's
  own words before calling it deletion.
- **An object the user shared publicly before deleting.** The public copy is a different address; the question is whether
  the original URL revokes.
- **A thumbnail or preview that survives while the original does not.** Real, but it is a smaller claim; name it as such.
- **A 200 whose body is the application's error shell.** Check content type and length against the before-measurement.

## WHAT IT PAYS

It pays as a privacy claim with a real user-visible consequence: the user removed content and it is still readable. Where
the content is an identity document, a receipt, a signed contract or a private message, the argument writes itself and the
severity is set by the file's nature, not by the mechanism. Where the content is trivial, it pays little, and the honest
report says so. The strongest version is the one where deletion is what a user relies on to revoke another party's access -
a shared workspace, a team membership - because there the promise is explicit and the failure is a live permission.

## BENCHMARK

Accepted:

- The product's deletion claim quoted, the before-measurement, and the post-deletion requests in the three positions.
- The list-versus-URL pair, and the id control's answer.
- The timestamps, including the second check where a window was tested.

Rejected:

- "Deleted file is still accessible" with no before-measurement.
- A 200 from a browser cache presented as a server response.
- A finding inside a documented retention window, filed as if it were indefinite.
- A test on another user's deleted content.
- A severity argued without naming what the content was.
- An id-enumeration sweep reported as one finding with a count of files.

## SOURCES

- [S1] https://hackerone.com/reports/300179 - Mavenlink, 2017-12-23: an eight-digit attachment id answering any user, still
  answering after the portfolio and file were deleted, resolved low and triaged as IDOR, with the application's own
  "Private Profile" boundary quoted as the impact argument. Read 2026-12-10.
- [S2] https://hackerone.com/reports/3467641 - Basecamp's Active Storage URLs, cited for the serving path this file's
  deletion test runs against; read in full in `playbooks/unauthenticated-asset-url.md`.
- [S3] https://hackerone.com/reports/231917 - Nextcloud's preview endpoint answering before the share password, the side
  door that survives a protected share; read in full in `playbooks/unauthenticated-asset-url.md`.
