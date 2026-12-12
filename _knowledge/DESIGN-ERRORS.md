# What this architecture gets wrong by design

An operator's model of SAP Commerce Cloud, built from SAP's own documentation and from what the platform's own
developers say in public. The weaknesses below are not bugs in a deployment: they are the shape of the product, and a
deployment inherits them until something is configured against them. Rows are cited by number in the stack files.

Written 2026-12-07 and read against the first live deployment we had to hand. Where a measurement is quoted it names the
target and the date; the programme's own record holds the fuller detail, and this file holds only what generalises.

## 1. Two scopes and one role claim decide everything

The OCC specification declares exactly two security definitions, both at `https://{oauth2_url}/authorizationserver/oauth/token`:
`oauth2_Password` with scope `basic`, and `oauth2_client_credentials` with scope `extended` (S43 V). ASM's webservice
declares `oauth2 basic` for its own operations (S29 V). That is the whole authorisation vocabulary a reader sees in the
spec, and it explains the behaviour that costs lanes time:

- A **client token** is a token with no person behind it. Its reach is whatever roles its client was given. SAP's own
  answer on the community forum is blunt: a client with `ROLE_TRUSTED_CLIENT` "has got specific, extended rights", and
  the person asking had used one to read a registered user's cart (S3 O). The client-credentials scope is named
  `extended` for that reason.
- A **user token** is a person. Its roles come from the customer's groups, and `ROLE_CUSTOMERMANAGERGROUP` is what makes
  one customer able to read another's data, which is how SAP's own forum answers the question "how do I stop users
  fetching other users' orders" (S4 O).
- The same Spring OAuth implementation returns the **same token** for the same client or user rather than minting a new
  one, which is why a token appears to be shared across machines (S3 O).

So the security question on this stack is never "is there a token". It is "which client issued it, and which roles does
it carry". The published admin-token case is the extreme: a client created from a sample script, still holding the
documented sample secret, minting a token whose `roles` claim reads `ROLE_ADMINGROUP` (S13 V, S14 O). One measured estate shows the same mechanism working in the harmless direction: the shipped Android client mints a real,
cross-brand-accepted token that carries `ROLE_CLIENT` and `ROLE_GUEST` and therefore reaches nothing extra (row 22).

## 2. The cart is a server object with two identities, and the guid is the anonymous one

A cart is created against `/{baseSiteId}/users/{userId}/carts`, where `userId` can be the literal `anonymous`. The cart
id is **a cart code for a logged-in user and a guid for an anonymous one** (S2 O). SAP's forum answer states the
consequence without hedging: "Access to anonymous cart is done by its guid and is not restricted. So if you know guid
you can access cart. Such behaviour allow assign such cart to user after he will login" (S3 O).

Two properties follow, and both are load-bearing:

1. **A guid is a bearer credential for a cart.** Anyone holding it reads and writes that cart. Cart confidentiality
   reduces to guid secrecy, which is why guid provenance (does it escape into a URL, referrer, fragment or
   `postMessage`) is a real question on any deployment, and why any marketing link or newsletter that carries a guid
   deserves the same question.
2. **The merge on login is an authorisation decision made on a caller-supplied id.** The controller signature is
   `createCart(String oldCartId, String toMergeCartGuid, String fields)` (S1 V), so the caller names the cart to adopt.
   The defence is server-side and has to be there; the shape gives the attacker nothing to guess if it is.

ASM adds a third path to the same object: `POST /assistedservicewebservices/bind-cart` with `cartId` and `customerId`
binds a customer to an anonymous cart, documented in the ASM webservice itself (S29 V) and wired into Spartacus as
`asmBindCart` (S30 V). It is a second, differently-guarded way to do what the merge does.

## 3. The storefront is not a session, it is a bearer in browser storage

Spartacus holds the access token in `localStorage` and sends it as `Authorization: Bearer`; the persisted auth state
carries `token`, `userId` and `redirectUrl` (S31 V, S41 V). Three consequences:

- Cookie-based testing on the storefront's API is wasted effort. Every cookie attempt returns
  `401 full-authentication-required`, which one measured estate already paid for.
- Any script execution on the storefront origin is full account takeover, because the token is readable rather than
  httpOnly. The XSS class on that estate's rendered storefront measured closed, and the consequence is why the
  class mattered.
- `redirectUrl` persists next to the token, so the post-login navigation target is state that survives a reload. The
  platform's own version of this class was scored 9.6 and shipped a HotNews note (S26 V, S27 V): the URLs called when a
  login form is submitted were not properly validated. The storefront's version is worth one careful read of how
  `redirectUrl` is set and constrained.

## 4. Identifiers are minted, and the API takes both an identity and an object

Every per-user route carries `userId` in the path, and every object route carries the object's own identifier: an order
code, a cart guid or code, a consignment entry number. Two different checks can therefore answer a request, the token's
identity or the object's owner, and the platform's design puts the decision in the controller (`@Secured` plus a
validation step), which is exactly where a customised build diverges from the base. The published order-code CVE class
exists because the object identifier, not the token, was the control: an anonymous order is protected by its code plus a
client token (S4 O), and order codes on the estate we measured are a `00001234`-style sequence. Sequential identifiers plus
a code-as-control model is the highest-value BOLA precondition on the stack.

## 5. ASM is an impersonation subsystem, shipped, with its own webservice

The Assisted Service Module exists so an agent can act as a customer. It has its own webservice namespace
(`/assistedservicewebservices/...`), its own verbs (customer search, customer lists, bind-cart, create customer, session
events: S29 V, S30 V) and its own auth scope (`basic`). The product's design assumption is "the caller is an agent".
That assumption is the weakness class: any request that reaches those operations without an agent's role is an
impersonation or an enumeration. The published ASM CVE is mild on its own (customer data in the request URL, recorded in
server logs, 2.7: S9 V) but it is the same family: the ASM operations put customer data in places it should not be.

Where a deployment's ASM work has stopped at `/asm/emulate` and `/asm/customers` returning 404, nothing has been said
about the product: those are not the paths the product documents.

## 6. The loyalty module matches data, not ownership

A loyalty record is keyed on data: card number, member number, and a lookup that takes last name, date of birth and
postcode. The module's job is to find a member from partial data, which makes the search endpoint a matching oracle by
design; its authorisation is a role on the endpoint, not a check that the caller owns the record. On a B2C estate that is
the class a stranger can act on with no account at all, and the interesting questions are what the response carries
beyond a balance and whether an invalid identity and a valid one are distinguishable.

## 7. Caching and sorting are both decided by the framework, not by the page

Two published classes come from the same place, the framework writing a header or a query on the developer's behalf:

- **Caching.** `@CacheControl(directive = PUBLIC, maxAge = 120)` on a per-user orders controller is a one-line mistake
  that hands every order list to the CDN for two minutes (S6 O, S5 V). An edge that will cache an anonymous API response
  for an hour when the controller says public makes the failure mode live.
- **Sorting.** The 2026 SQL injection is in an out-of-the-box list API that puts the caller's sort input into a query;
  the workaround is to disable the parameter and lose sorting (S17 V, S18 O, S19 O). A storefront that offers sorting on
  a list endpoint is offering the parameter.

## 8. "Validation" means code execution when the caller chooses the language

The form validator takes `targets`, `expressions` and `languages` and evaluates the expression server-side. In the
published case the caller could set `languages=BEANSHELL`, and the response was a boolean oracle over the application's
own configuration (S32 O). The design assumption is that an administrator configures the rules. The endpoint enforces no
such assumption, which is why it produced a CVSS 10.0 on the estate we measured.

## 9. The version is not exposed, so CVE matching is by behaviour

Nothing in a typical estate's headers, `api-docs` envelope, error bodies or bundles carries a platform version, so every
CVE has to be tested as a behaviour rather than looked up against a banner: the sort parameter either errors or does
not, the orders response either says `public` or does not, the sample client either mints a token or does not. That is
cheap, and it is the reason the rows in this library are organised by precondition rather than by version.
