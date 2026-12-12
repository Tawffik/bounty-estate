# Programme rejections, one line each

Running list, 2026-12-10. Every line is a programme this lane looked at and did not test, with the
reason and where the reason was read. The point is that the next target pick is a filter rather
than a guess.

| Programme | Verdict | Reason, and where it was read |
| --- | --- | --- |
| Chime | not a HackerOne programme | The H1 page 404s and the programme is on Bugcrowd; chime.com/.well-known/security.txt names it. Read 05:58 EET. |
| Temu | in scope, blocked on accounts | Scope and rules read in full (partner.temu.com in scope since 2026-09-28). The pair needs two buyer accounts or seller onboarding, which is his decision. |
| Hubstaff | closed after a full surface read | H1 lists it as an External Program with no scope or rewards table; the vendor page pays $100 flat and names hubstaff.com, app., tasks. and hubstafftalent.net. 375 pages opened, one negative on `search[type]`, one properly escaped reflection. Read 07:35 EET. |
| PubNub | primitive does not fit | App Context objects exist but "App Context is a keyset-level feature", so there is no identifier one account can send that resolves to another account's object. The only testable boundary is our own token grants inside a keyset we control, which is an app developer's bug. Read 07:36 EET. |
| Todoist | no cash, and the API host is not a target | Rewards are Todoist Pro time, 3 months at Low to 10 years at Critical. Eligible targets are www.todoist.com, app.todoist.com, www.twist.com and the clients; the API host is absent. Read 07:37 EET. |
| TradingView | scope passes, no pair | Cash, up to $5,000 Critical, and "Errors in tools, widgets, or APIs" is a named category. The vault holds one account, and a second would need a registration he has not approved. Read 07:37 EET. |
| Chess.com | primitive does not fit | The documented Published-Data API is read-only and explicitly excludes "private information that is restricted to the logged in user", so every per-user object with a mutation sits on an undocumented web API. Read 07:37 EET. |
| SoundCloud | **passes** | Bugcrowd, cash $200 to $4,500, and `api-*.soundcloud.com` is an in-scope target by name. The API is documented, OAuth-scoped, with per-user tracks, playlists and likes addressed by id and mutations attached. Pair held: sc1 and sc2. Read 07:37 EET. |

## The filter this list produces

Before spending a pass on any programme, three checks in this order:

1. **Does the platform have a documented object with an identifier one account can send that
   resolves to another account's object, and is the boundary the platform's rather than an app's?**
   Two of the eight above died here (PubNub, Chess.com) and both would have been dropped in ten
   minutes had the check come first.
2. **Does the programme pay cash, and is the API host a named target?** Two more died here (Todoist
   on both counts).
3. **Does the estate already hold two accounts on the same tenant?** One died here (TradingView),
   and it is the only one of the three that cannot be answered from a page.
