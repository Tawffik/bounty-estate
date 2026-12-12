fetched 2026-12-07 15:49  by the lifecycle lane from https://blog.saleheddinetouil.tech/posts/bugbounty-cross-user-chat-idor-no-owner-check/

Any Session Could Read Anyone's Chat - Sbeve Blog — blog.saleheddinetouil.tech (2026-02-18)
https://blog.saleheddinetouil.tech/posts/bugbounty-cross-user-chat-idor-no-owner-check/

Any Session Could Read Anyone's Chat - Sbeve Blog

The target was a chat product: you open a conversation, you send messages, an assistant replies, and the transcript lives server-side so you can come back to it. Every conversation had a UUID, and the client fetched history through `GET /api/conversations/{id}`. My first question with any endpoint shaped like that is boring but reliable: if I ask for a conversation ID that isn’t mine, does the server care?

It did not.

## The endpoint that trusted the ID and nothing else#

Sessions here were anonymous. Hitting the create-conversation endpoint minted a session cookie with a unique user identifier baked into it, no login required. That’s fine on its own. The problem was what the read endpoint used to authorize.

I ran the flow with two completely separate sessions. First session creates a conversation and sends a message with some obviously-sensitive filler in it. Second session is a brand new identity with its own cookie and its own user ID. Then I had the second session request the first session’s conversation:

```
# session A creates a conversation, gets conv id + cookie A, sends a message
# session B is a fresh identity with cookie B and a different user id

curl -s "https://api.example.com/api/conversations/$CONV_A" \
  -H "Cookie: sid=$COOKIE_B"
```

Back came session A’s complete message history. Every turn, user and assistant, in full. The server never compared the requesting session’s user ID against the conversation’s owner. The only thing it checked was that you presented a valid session and a valid conversation UUID. Ownership wasn’t part of the decision.

```
{
  "messages": [
    {"role": "assistant", "message": "..."},
    {"role": "user", "message": "<the private thing session A typed>"},
    {"role": "assistant", "message": "..."}
  ]
}
```

I confirmed the two identities really were distinct by decoding the user ID out of each session cookie. Different IDs, and session B still read session A’s transcript clean. That’s textbook broken object level authorization: the object reference is honored, the authorization behind it is missing.

## The “but the IDs are UUIDs” objection#

The obvious pushback is that conversation IDs are random UUIDs, so you can’t just count from one to the next. True, and I said so in the report rather than pretending it away. But UUID-as-a-secret is a weak control, and there were several realistic ways to come by valid IDs:

- Conversation IDs travel in URLs and request paths, so they leak through referrers, browser history, and shared links.
- The same platform had a permissive cross-origin policy on other endpoints, which meant an attacker page could pull IDs through a victim’s own browser.
- There was no rate limiting worth the name, so even blind enumeration wasn’t off the table for a determined attacker.

The point I stressed: the authorization gap is the vulnerability. The UUID is just how thin the wall is. A missing ownership check protected only by “you probably don’t know the ID” is one leaked link away from mass disclosure.

## Why the content made it worse#

A chat assistant invites people to type things they’d never put in a public box. Across the product’s topic areas you had health questions, money questions, and the general human habit of pasting whatever’s on hand into a text field, including things that look like credentials. Whatever a user shared, another party who obtained the conversation ID could read it back in full, with no account and no relationship to the victim.

I rated it high and kept the framing honest: full-history read across users, real personal-data exposure, no integrity or availability angle. I didn’t reach for critical, because exploitation still needs a conversation ID, and I said exactly how thin that requirement is instead of dressing it up.

## The fix#

The read endpoint has to verify that the session requesting a conversation is the one that owns it, and return a flat 403 otherwise. Concretely: match the user identifier carried in the session against the conversation’s stored owner before returning a single byte. Then audit every sibling verb on the same resource, the reads, the updates, the deletes, because an ownership check bolted onto `GET` alone is worthless if `DELETE` still trusts the raw ID.

The habit worth repeating: when a resource is addressed by an ID you can hold in your hand, always run it from a second, unrelated identity. Owner-reads-own tells you nothing. Stranger-reads-yours tells you everything.

Author Saleh Eddine Touil

Published at 2026-02-18