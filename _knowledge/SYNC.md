# The mirror: what was compared, when, and what it said

`_knowledge/` here is the source of truth, and `Tawffik/hunt-method-layer` is its mirror, written from here by
`scripts/sync-knowledge.py`. The mirror is private. A record of the mirror that lives only in the mirror is a
record nobody can read, so this file is the record on this side: one row per record file, saying what was
compared against what, when, and how the comparison was made.

`scripts/knowledge-sync-check.py` checks this file and prints one line. It rewrites the table below after a
live comparison (`--record`), and it refuses a table that does not hold: a record file with no row, a row
with no date or no source, a row that calls the mirror older while carrying a smaller primary, a live row
without a hash on both sides, and a row recorded before the file it describes last changed.

**The record does not carry itself.** `SYNC.md` is mirrored like every other file, but a row for it would
change every time this table changed, so a live comparison reports it in its own line instead.

## How a comparison is made, and with what

Two ways, and the record says which one produced each row:

- **A checkout of the mirror.** `sync-knowledge.py --check --adopt` compares the whole library and the owner
  record file by file, and writes nothing. `--adopt` is passed because a fresh clone carries no
  `.sync-state.json`, and without it the comparison refuses before comparing anything.
- **Copies fetched one at a time.** A lane that can read the mirror through the connected GitHub integration
  and cannot clone it fetches each record file and passes the directory as `--mirror-files`. That compares
  the record files only, byte for byte, and it is how the rows below were made.

The credential in both cases is the same one: the GitHub connection this estate already holds for the account
`Tawffik` (`ghconn-01M8786P5BVPW5B7QRY39VEM7W`), used through the integration, so its scope is that
connection's read access and nothing wider. No token was minted for this and no stored secret was read: the
integration returns file contents, and this check never sees a credential.

## What the record says

<!-- record:begin -->
| file | state | how | mirror | primary | observed | source |
| --- | --- | --- | --- | --- | --- | --- |
| CAPABILITIES.md | same | live | sha256:261f0e18cf5313e4da69ac1836eec673aba9d06df7e8d0024cc4c4a5769590e1 | sha256:261f0e18cf5313e4da69ac1836eec673aba9d06df7e8d0024cc4c4a5769590e1 | 2026-12-12T01:00:56+02:00 | live comparison, the checkout at ../hunt-method-layer |
| CATALOGUE.md | same | live | sha256:3ddf5b0c7cdddc07f39cdb5ba47ac98df0a98b6d22dbfb09ee6e14989fa55604 | sha256:3ddf5b0c7cdddc07f39cdb5ba47ac98df0a98b6d22dbfb09ee6e14989fa55604 | 2026-12-12T01:00:56+02:00 | live comparison, the checkout at ../hunt-method-layer |
| CONTRACT.md | same | live | sha256:01321dbbbb5071ee83cc7a687745cbd72feb53042eeb8a13c1d9751f9581fca7 | sha256:01321dbbbb5071ee83cc7a687745cbd72feb53042eeb8a13c1d9751f9581fca7 | 2026-12-09T19:35:19+02:00 | live comparison, the checkout at /tmp/hunt-method-layer |
| DESIGN-ERRORS.md | same | live | sha256:a963a94891f88056f784519af18675c814ec2dd298899220845017d4ffc56351 | sha256:a963a94891f88056f784519af18675c814ec2dd298899220845017d4ffc56351 | 2026-12-09T10:39:25+02:00 | live comparison, the checkout at /tmp/m3 |
| EXCLUSIONS-AUDIT.md | same | live | sha256:be161d93bf569ef04b4821ac85b3f3a334cc201be891a1ae09733a9e923c0adf | sha256:be161d93bf569ef04b4821ac85b3f3a334cc201be891a1ae09733a9e923c0adf | 2026-12-09T10:39:25+02:00 | live comparison, the checkout at /tmp/m3 |
| GAPS.md | same | live | sha256:f459dd71a14e339345a38a48fe3b76a54161c2b9edbebc693254060d1c21d696 | sha256:f459dd71a14e339345a38a48fe3b76a54161c2b9edbebc693254060d1c21d696 | 2026-12-09T19:35:19+02:00 | live comparison, the checkout at /tmp/hunt-method-layer |
| IDENTITY-AND-PERMISSIONS.md | same | live | sha256:19d81180f00bdf6ec4bab25f82241da4127bc2a5a3c3dee11588e44d48335ca3 | sha256:19d81180f00bdf6ec4bab25f82241da4127bc2a5a3c3dee11588e44d48335ca3 | 2026-12-12T01:00:56+02:00 | live comparison, the checkout at ../hunt-method-layer |
| LANES.md | same | live | sha256:178d53f1568df887731cffdc34ee5109257f1ef19b8ec1f2ae3fe1844da04f2a | sha256:178d53f1568df887731cffdc34ee5109257f1ef19b8ec1f2ae3fe1844da04f2a | 2026-12-12T01:00:56+02:00 | live comparison, the checkout at ../hunt-method-layer |
| METHOD.md | same | live | sha256:d2acace3a4945185cc160233cbcf9a3503a914b211138ccb69577dd5b2b55bd7 | sha256:d2acace3a4945185cc160233cbcf9a3503a914b211138ccb69577dd5b2b55bd7 | 2026-12-12T01:00:56+02:00 | live comparison, the checkout at ../hunt-method-layer |
| PROGRAMME-REJECTIONS-2026-12-10.md | same | live | sha256:cdb2513bc4d07955b26f15668780f7840fa86e813bda59f19048bf330e44df9a | sha256:cdb2513bc4d07955b26f15668780f7840fa86e813bda59f19048bf330e44df9a | 2026-12-12T01:00:56+02:00 | live comparison, the checkout at ../hunt-method-layer |
| README.md | same | live | sha256:f77f41ecce4e7a53fffa6463f00f51e8e41fcfcf3001466da5e39189985ac38f | sha256:f77f41ecce4e7a53fffa6463f00f51e8e41fcfcf3001466da5e39189985ac38f | 2026-12-12T01:00:56+02:00 | live comparison, the checkout at ../hunt-method-layer |
| REPORT-2026-12-08-0700.md | same | live | sha256:d49338972434acf191d8ab5504b77606fa646390df8cd0feea7acb3cf622ab76 | sha256:d49338972434acf191d8ab5504b77606fa646390df8cd0feea7acb3cf622ab76 | 2026-12-09T10:39:25+02:00 | live comparison, the checkout at /tmp/m3 |
| RUNS.md | same | live | sha256:c58ef5514bcdd01c637dcdb7410e9ff91cac1d82f5562a65ff7446fabd222cb7 | sha256:c58ef5514bcdd01c637dcdb7410e9ff91cac1d82f5562a65ff7446fabd222cb7 | 2026-12-12T01:00:56+02:00 | live comparison, the checkout at ../hunt-method-layer |
| SCOPE-DISAGREEMENTS-2026-12-10.md | same | live | sha256:9050bb1c1df17d27b20d5c77b08da102d08efa102ce6c1ddb5b39d4c1c63d1c3 | sha256:9050bb1c1df17d27b20d5c77b08da102d08efa102ce6c1ddb5b39d4c1c63d1c3 | 2026-12-12T01:00:56+02:00 | live comparison, the checkout at ../hunt-method-layer |
| SCOPE-READING.md | same | live | sha256:b47a4d5f1302267e4600e85fe0d07705053e2f20957817b286e6962a17789056 | sha256:b47a4d5f1302267e4600e85fe0d07705053e2f20957817b286e6962a17789056 | 2026-12-12T01:00:56+02:00 | live comparison, the checkout at ../hunt-method-layer |
| STAGE-KNOWLEDGE.md | same | live | sha256:cde2885c518a7eaaa0d0bda6258f5b9c64345b9d71b5d09d6618fae7af4fa00b | sha256:cde2885c518a7eaaa0d0bda6258f5b9c64345b9d71b5d09d6618fae7af4fa00b | 2026-12-12T01:00:56+02:00 | live comparison, the checkout at ../hunt-method-layer |
| STRUCTURE.md | same | live | sha256:62a651fb2acb0480122ca2a54bb0e9e1f495ac0b11ea3289257655561886e356 | sha256:62a651fb2acb0480122ca2a54bb0e9e1f495ac0b11ea3289257655561886e356 | 2026-12-12T01:00:56+02:00 | live comparison, the checkout at ../hunt-method-layer |
| STUDY-LIBRARY.md | same | live | sha256:cd3977ff8abc696da7b3ff806a777519caaf38d4eccd4f689ec9100aef97a7a9 | sha256:cd3977ff8abc696da7b3ff806a777519caaf38d4eccd4f689ec9100aef97a7a9 | 2026-12-12T01:00:56+02:00 | live comparison, the checkout at ../hunt-method-layer |
<!-- record:end -->

## The refresh of 2026-12-09

The drift this file exists to see was real, and it was closed the same day, in one direction only:

| what | value |
| --- | --- |
| primary commit copied from | `6943040` |
| the mirror before | `71feb8c`, last written from the primary at `97ed78ff` |
| pre-sync snapshot in the mirror | `e3b0505`, an empty commit marking the state the mirror was in, so anything that existed only there is one commit away |
| the mirror after | `09f807f` |
| copied | 60 file(s) updated and 20 added, of the 287 under `_knowledge/` and the 7 owner record files |
| taken from the mirror back into the primary | nothing: the copy runs one way, and no file was merged by hand |
| verified by | `sync-knowledge.py --check` after the copy, which printed `clean: the mirror matches the primary` |

`CAPABILITIES.md` and `CATALOGUE.md` were absent from the mirror rather than older copies - both were added to
the library after its last sync - and they were copied like the rest. `SYNC.md` itself is not in the mirror
yet: it does not exist in the primary at `6943040`, and the mirror is written from the primary rather than from
here, so it arrives with the next refresh after this file lands.

## How a push to the mirror is made

Reading the mirror needs nothing beyond the connection above. Writing to it needs a credential, and there is
one pattern. It was used for the refreshes on 2026-12-09 and is to be used for every one after it:

1. `tools vault write-file` copies the vault's "GitHub token Tawffik - all repos" password into a mode-0600
   file in the sandbox. The value is never printed, never echoed where it would show, and never written into
   a tracked file or a commit message.
2. The command that needs it reads it there, so it exists only for the length of that command:
   `git -c http.extraheader="Authorization: Basic $(printf 'x-access-token:%s' "$(cat "$FILE")" | base64 -w0)"
   push origin main`.
3. The file and its directory are deleted as soon as the push lands, and the clone is left with no
   `extraheader` in its config.

A lane that invents its own way of holding that token - a tracked `.netrc`, a token in a remote URL, a token
pasted into a commit message - has broken the one rule the secret scan exists to enforce. The scope used is
the token's own: nothing wider was asked for, and nothing narrower was available.

## What a state means

- `same` - a live comparison found the two copies identical, byte for byte, and the row carries both hashes.
- `differs` - a live comparison found them different, and the check prints the first line that differs.
- `absent` - the mirror holds no copy of a file the primary has. A file added here and not yet mirrored reads
  this way, and it is a sync that has not run, not a defect in the mirror.
- `older` - a statement carried from elsewhere: the mirror held an earlier copy. Both sizes are on the row,
  and the mirror's is smaller.
- `not-named-older` - the same measurement covered the file and did not name it as older.
- `not-observed` - nothing has ever said what the mirror holds for this file.

## How the refresh above was pushed

Reading the mirror needs nothing beyond the connection above. Writing to it took a credential, and the refresh above
used the vault item "GitHub token Tawffik - all repos" through `tools vault write-file`, which copies the password
into a mode-0600 file for the length of one command; the value was not printed and was not written into a tracked
file or a commit message. The file and its directory were deleted as soon as the push landed, and the clone was left
with no `extraheader` in its config. The scope used was the token's own: nothing wider was asked for, and nothing
narrower was available.

What a push to the mirror must and must not do is a standing rule, so it lives in `_knowledge/LANES.md` under
"The push lane" rather than here.

## What this does not claim

It does not sync, and it does not decide which side is right. The sync rewrites files other lanes own, and
running it unattended is the hazard this record exists to see rather than the fix for it. A `differs` or
`absent` row is a question for the lane that owns the file: the mirror is ahead, or the primary is, and only
the file's owner can say which. A row is also a dated observation, not a claim about now: the check prints the
record files whose size has changed here since the row was written, and leaves the row alone until a live
comparison replaces it.
