run 2026-12-04 by the mattermost lane, our own measurement, not a public source

The two findings this capture serves were measured in one session on the lab instance
`bugcrowd-tawfik-2026.cloud.mattermost.com` (Mattermost Cloud, server 12.1.1, Playbooks plugin 2.12.1), with
`zzmember2` and `zzreader` as plain team members holding no role on the run, no playbook membership, no run
participation and no membership of the run's channel, and `tawfiksoliman` as the administrator whose objects they are.
Tokens and user identifiers are masked in the stored steps, which are the run's own record in this repository:
`programmes/mattermost/reports/finding-2-private-run-read/evidence/` and
`programmes/mattermost/reports/finding-3-status-updates-private-run/evidence/`, one file per step.

The steps below are copied from those files. The refusal and the 200 are in the same session and minutes apart, which is
what makes them a pair rather than two unrelated answers.

Step 2 of the run-read finding: the member fetches a run that lives in a channel it cannot read.

```
# Step 2: member reads a run that lives in a private channel
# Request: GET /plugins/playbooks/api/v0/runs/11mjhcbc9pf4fgar7ufm3s1zur
# Actor: zzmember2 (plain team member; not a playbook member; not a member of the run's channel)
# Captured from the live session on the lab instance, 4 Dec 2026. Tokens and user identifiers masked.

HTTP/1.1 200 OK
```

The same object carries the unpublished retrospective - `retrospective_published_at: 0` - which is the field the report turns on (lines 129-130 of the same step):

```
  "retrospective": "",
  "retrospective_published_at": 0,
```

Step 4 of the run-read finding: the same account, the same session, refused the run's channel.

```
# Step 4: same account is refused the run's channel
# Request: GET /api/v4/channels/jr97jbs6ibfr9y4sk15gkzt1ze
# Actor: zzmember2 (plain team member; not a playbook member; not a member of the run's channel)
# Captured from the live session on the lab instance, 4 Dec 2026. Tokens and user identifiers masked.

HTTP/1.1 403 Forbidden

(The body is the provider's access-denied page, an HTML redirect to customers.mattermost.com/cloud/inaccessible. No channel object was returned.)
```

Step 7 of the status-updates finding: the text written inside that channel, returned to an account the channel refuses.

```
# Step 7: Reads the status updates: the private channel's text comes back
# Request: GET /plugins/playbooks/api/v0/runs/8bb7oj9ompru7ygrz4xizy75zc/status-updates
# Actor: zzreader (plain team member; not a playbook member; not a run participant; not a member of the run's channel)
# Captured from the live session on the lab instance, 4 Dec 2026. Tokens and user identifiers masked.

HTTP/1.1 200

[{"id": "95jk8fr4win33edb7uhussmnua",
  "create_at": 1796409405036,
  "delete_at": 0,
  "message": "SECRET-STATUS-TEXT-4821",
  "author_user_name": "tawfiksoliman"}]

The message is the text written in step 2, inside a channel that refuses this account
in steps 3-5. The author username is attached by the same handler.
```

Step 4 of the status-updates finding: the same account refused the channel's posts, which is the control that separates this from a channel that simply answers everyone.

```
# Step 4: Refused the channel's posts
# Request: GET /api/v4/channels/ferksprn9jbn98q5ye6nwauicy/posts
# Actor: zzreader (plain team member; not a playbook member; not a run participant; not a member of the run's channel)
# Captured from the live session on the lab instance, 4 Dec 2026. Tokens and user identifiers masked.

HTTP/1.1 403

(Provider access-denied page, as in step 3. No post was returned, including the status
update written in step 2.)
```
