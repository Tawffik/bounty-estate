# Idea: object-id-trusted-from-client

7 entries: WEB-01, WEB-02, WEB-05, WEB-06, WEB-07, WEB-08, MOB-05.

## What the idea is

The caller supplies an identifier, the server fetches the object by it, and the only question it asks is whether the caller is authenticated. Ownership is never compared, so the identifier is the authorization.

## The entries

| Id | Target | Surface | Precondition | What it adds to the idea |
| --- | --- | --- | --- | --- |
| `WEB-01` | PayPal | mutation | two-accounts | The permission check was on the container (may this caller create a secondary user in its own account) and never on the object (does the user id in the body belong to this account). |
| `WEB-02` | Shopify | graphql | needs-object | The GraphQL resolver decoded the global id and fetched the invoice, and checked that the caller was authenticated staff without checking that the invoice belonged to the caller's shop. |
| `WEB-05` | Yelp | mutation | two-accounts | The payment instrument was selected by a client-supplied id and the server charged whatever that id resolved to, without asking whether the caller owned it. |
| `WEB-06` | Reddit | mutation | two-accounts | An update endpoint keyed on an identifier supplied by the caller, where the identifier is a profile-scoped object rather than the session's own profile. |
| `WEB-07` | HackerOne | graphql | two-accounts | The mutation took its authorization context from the page the user was on (the organization in the route) and resolved campaign_id globally. |
| `WEB-08` | HackerOne | list-endpoint | one-account | A search endpoint accepted the tenant as a request parameter and used it as the scope, so the tenant identifier became the authorization. |
| `MOB-05` | TikTok | detail-endpoint | needs-object | The mobile client's endpoint checked that the caller was authenticated and not that the caller was entitled to this account's content, which is the API version of the same missing ownership check. |

## What varies, and what that tells you

**What varies.** Where the identifier arrives (a body field, a GraphQL global id, a query parameter, a tenant parameter), what it names (a user, an invoice, a saved card, a profile, a campaign, a tenant, a video), and what the check actually covered (authentication only, the container, the UI route).

**What that tells you.** The GraphQL cases (WEB-02, WEB-07, WEB-12) show the check sitting on the operation while the argument is resolved globally, so the question to ask of a GraphQL target is which resolver fetches by id. The REST cases show the same thing with a parameter. The ones that need two accounts (WEB-01, WEB-05) are the ones worth spending a second account on, because a card or a user object is where the impact lands. When the object is resolved through the session instead of an id, the whole family disappears, which is why the fix is always the same sentence.

