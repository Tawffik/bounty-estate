# Duplicate check - <candidate>

Written **before** the first request goes out, and completed before anything is filed. A candidate without this file
does not exist, and a candidate whose record blocks are incomplete is not ready to file. `scripts/dupe_record_check.py`
reads the blocks below and refuses the candidate if any block is missing a field.

Date:
Programme:
Surface / endpoint:
Class card: `_knowledge/classes/CARDS/<CLASS>.md`
Claim in one sentence:

## Record

One block per source actually searched, at least two blocks. Copy the block, do not retype the fields.

```
searched: <the exact query or the exact page you opened>
where: <the source: hacktivity url, advisory id, repo, issue tracker, our own repo path>
when: <YYYY-MM-DD, the day you looked>
returned: <what came back, in one line; "nothing matching this route" is a valid answer, a blank is not>
```

```
searched:
where:
when:
returned:
```

```
searched:
where:
when:
returned:
```

Sources that must be covered when they exist for the product: the programme's disclosed reports or hacktivity, the
vendor's advisories and CVE records, the public issue tracker or fix commit, and our own repository and mailboxes.

## Verdict

`clear` / `duplicate` / `known and fixed` / `cannot tell`, with the one sentence that would change it. `cannot tell` is
a valid verdict and blocks filing until it changes.
