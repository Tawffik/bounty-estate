# Scenarios from published reports

One entry per real, published report: what the target was and what the researcher could do, the idea that
travels, the precondition a reader can check on a target they have not looked at, and why it was missed or
what would have stopped it. Grouped by domain, each entry tagged with five values so the corpus can be filtered.

**Admission rule (mechanical, applied to every entry):** the original can be opened; the report contains a
request or an observable rather than a description of a category; the idea can be moved to a target the report
does not mention. Any one missing and the entry is not here. Where only a summary was readable, the entry says
`programme summary only`.

**Grades.** V - the finder or the maintainer is the source of the fact. O - one organisation's account.

**Total: 78 scenarios** across 11 domains. The CVE layer is separate, in
[CVES.md](CVES.md); it is not counted here.

## Count per domain

| Domain | Scenarios | Ids |
| --- | --- | --- |
| Web application authorization | 12 | WEB-01, WEB-02, WEB-03, WEB-05, WEB-06, WEB-07, WEB-08, WEB-09, WEB-10, WEB-11, WEB-12, WEB-13 |
| Business logic and money | 5 | BIZ-01, BIZ-02, BIZ-03, BIZ-04, BIZ-05 |
| Injection | 14 | INJ-01, INJ-02, INJ-03, INJ-04, INJ-05, INJ-06, INJ-07, INJ-08, INJ-09, INJ-10, INJ-11, INJ-12, INJ-13, INJ-14 |
| SSRF and request forgery | 5 | SSRF-01, SSRF-02, SSRF-03, SSRF-04, SSRF-05 |
| Authentication and session | 10 | AUTH-01, AUTH-02, AUTH-03, AUTH-04, AUTH-05, AUTH-06, AUTH-07, AUTH-08, AUTH-09, AUTH-10 |
| Cloud and metadata | 6 | CLOUD-01, CLOUD-02, CLOUD-03, CLOUD-04, CLOUD-05, CLOUD-06 |
| Mobile and API | 5 | MOB-01, MOB-02, MOB-03, MOB-04, MOB-05 |
| CI/CD and supply chain | 5 | CI-01, CI-02, CI-03, CI-04, CI-05 |
| Cryptography misuse | 4 | CRY-01, CRY-02, CRY-03, CRY-04 |
| Unusual, product-shape dependent | 8 | UNU-01, UNU-02, UNU-03, UNU-04, UNU-05, UNU-06, UNU-07, UNU-08 |
| Agent and LLM surfaces | 4 | AI-01, AI-02, AI-03, AI-04 |

## Count per idea key

A key with three or more entries has its own page under `IDEAS/`. The count includes CVE-layer entries, so a key can show a CVE and live reports on the same page.

| Idea key | Entries | Page |
| --- | --- | --- |
| [object-id-trusted-from-client](IDEAS/object-id-trusted-from-client.md) | 7 | |
| [a-later-layer-interprets-the-value](IDEAS/a-later-layer-interprets-the-value.md) | 6 | |
| [server-fetches-a-url-the-caller-chose](IDEAS/server-fetches-a-url-the-caller-chose.md) | 6 | |
| [build-trusts-what-it-does-not-verify](IDEAS/build-trusts-what-it-does-not-verify.md) | 5 | |
| [verification-completes-without-the-secret](IDEAS/verification-completes-without-the-secret.md) | 3 | |
| [permission-model-does-not-cover-the-surface](IDEAS/permission-model-does-not-cover-the-surface.md) | 3 | |
| [text-lands-in-an-html-context](IDEAS/text-lands-in-an-html-context.md) | 3 | |
| [redirect-validation-loses-to-a-parser](IDEAS/redirect-validation-loses-to-a-parser.md) | 3 | |
| [edge-and-origin-disagree-about-framing](IDEAS/edge-and-origin-disagree-about-framing.md) | 3 | |
| check-then-act-race | 2 | |
| [request-value-reaches-a-query](IDEAS/request-value-reaches-a-query.md) | 3 | |
| third-party-parser-decides-what-the-file-is | 2 | |
| control-plane-reachable-from-the-workload | 2 | |
| unverified-claim-trusted-by-relying-parties | 2 | |
| verifier-trusts-attacker-chosen-algorithm | 2 | |
| public-data-is-the-identity-proof | 2 | |
| [instructions-arrive-in-data](IDEAS/instructions-arrive-in-data.md) | 3 | |
| copy-feature-skips-source-check | 1 | |
| quantity-or-amount-trusted | 2 | |
| feature-flag-parameter-flips-visibility | 1 | |
| filter-language-is-a-query-language | 1 | |
| parser-resolves-entities-in-untrusted-document | 1 | |
| deserialization-gives-the-attacker-the-object-graph | 1 | |
| argument-injection-into-cli | 1 | |
| validator-resolves-then-client-resolves-again | 1 | |
| host-header-becomes-destination | 1 | |
| headless-browser-inside-the-trust-boundary | 1 | |
| session-issued-before-the-flow-completes | 1 | |
| bearer-session-token-is-enough | 1 | |
| grant-travels-with-a-receivable-object | 1 | |
| deep-link-is-an-unauthenticated-entry-point | 1 | |
| webview-bridge-is-native-capability | 1 | |
| client-shipped-secret-is-public | 1 | |
| secret-prefix-hash-is-extendable | 1 | |
| decryption-errors-are-an-oracle | 1 | |
| dangling-dns-record-is-claimable | 1 | |
| archive-entry-name-escapes-the-root | 1 | |
| polluted-property-reaches-a-gadget | 1 | |
| one-time-allowance-not-consumed | 1 | |
| pending-state-does-not-reserve-the-funds | 1 | |
| model-output-is-rendered-as-markup | 1 | |

## Web application authorization

WEB-04 and WEB-14 moved to the business-logic domain on 2026-12-07 as BIZ-04 and BIZ-05; those two ids are retired and never reused.

*Domain tag: `web`*

### WEB-01 - PayPal: a business account owner could add secondary users from other accounts

**Scenario.** A business account owner posted to /businessmanage/users/api/v1/users naming a user from a different PayPal business account. The account owner gained a login to that other account's user, with the privileges of the secondary user.

**Idea.** The permission check was on the container (may this caller create a secondary user in its own account) and never on the object (does the user id in the body belong to this account). A create endpoint that accepts an object id from another tenant is the whole bug.

**Precondition.** Two business accounts, one with a user worth taking over, and a create-user endpoint that takes a user identifier in the body.

**Why it was missed / what would have stopped it.** PayPal's summary says the issue was remediated and that it found no evidence of abuse; it does not name the control that failed. The control that would have stopped it is an ownership check on the referenced user, not just on the caller's own account.

**Tags.** domain: `web` | class: `authz / tenant boundary` | surface: `mutation` | precondition: `two-accounts` | idea: `object-id-trusted-from-client`

**Source.** https://hackerone.com/reports/415081 | published 2018-09-26 | grade V | programme summary only

### WEB-02 - Shopify: staff of any shop could read other merchants' billing documents through two GraphQL operations

**Scenario.** An authenticated staff member of any shop ran the BillingDocumentDownload and BillDetails GraphQL operations with a BillingInvoice id belonging to another shop. The responses carried that merchant's email, full address, invoice contents, card last four and type (or PayPal email) and shop name.

**Idea.** The GraphQL resolver decoded the global id and fetched the invoice, and checked that the caller was authenticated staff without checking that the invoice belonged to the caller's shop. A predictable, incremental identifier behind an operation that is authenticated but not scoped is the shape.

**Precondition.** Any staff account on any shop, and a billing document id that is incremental.

**Why it was missed / what would have stopped it.** The report does not say why it was missed. The control that did not exist: resolving the invoice through the caller's shop scope instead of fetching it by id and returning it.

**Tags.** domain: `web` | class: `authz / tenant boundary` | surface: `graphql` | precondition: `needs-object` | idea: `object-id-trusted-from-client`

**Source.** https://hackerone.com/reports/2207248 | published 2023-10-12 | grade V

### WEB-03 - GitLab: three small gaps in project templates let a user copy any group's private projects

**Scenario.** A user created a project with use_custom_template and a group_with_project_templates_id pointing at a group they could not read. The new project was populated from that group's private repository, confidential issues, snippets and merge requests.

**Idea.** A copy feature took the source group id from the request and never asked whether the caller could read the source; each of the three gaps (parameter allowlist, template lookup, copy) looked harmless on its own. The idea is that a feature which copies data across a boundary needs the boundary check at the source, not at the entry point.

**Precondition.** Permission to create a project in any group, and knowledge of a private group's id.

**Why it was missed / what would have stopped it.** The report walks the code path rather than naming a fix; the missing control is a read check on group_with_project_templates_id. GitLab paid $12,000 and fixed it.

**Tags.** domain: `web` | class: `authz / cross-tenant copy` | surface: `mutation` | precondition: `one-account` | idea: `copy-feature-skips-source-check`

**Source.** https://hackerone.com/reports/689314 | published 2019-09-06 | grade V


### WEB-05 - Yelp: pay for a food order with someone else's saved card

**Scenario.** A request to /checkout/transaction_platform carried a credit_card_id belonging to another Yelp user. The order was placed and charged to that card, and Yelp put the number of potentially affected saved cards at over 1.5 million.

**Idea.** The payment instrument was selected by a client-supplied id and the server charged whatever that id resolved to, without asking whether the caller owned it. Payment methods are objects like any other, and they are the object type where a wrong reference costs someone money.

**Precondition.** Two accounts, one with a saved card, and a checkout that takes a card identifier.

**Why it was missed / what would have stopped it.** Yelp says it validated and fixed within a few hours and does not describe the fix. The control that did not exist: binding the card id to the caller's account before charging it.

**Tags.** domain: `web` | class: `authz / payment instrument` | surface: `mutation` | precondition: `two-accounts` | idea: `object-id-trusted-from-client`

**Source.** https://hackerone.com/reports/391092 | published 2018-08-06 | grade V

### WEB-06 - Reddit: modify the profile links of any user

**Scenario.** A user's profile carries custom links and social links. The update request took the identifier of the profile or link set from the request body, and a second account's links could be replaced with the attacker's URLs.

**Idea.** An update endpoint keyed on an identifier supplied by the caller, where the identifier is a profile-scoped object rather than the session's own profile. Any edit-my-own-thing request that carries an id for the thing is worth testing with someone else's.

**Precondition.** Two accounts, and a profile-edit request that carries an object id.

**Why it was missed / what would have stopped it.** The report does not say why it was missed. The control that did not exist: deriving the profile from the session instead of accepting it from the body.

**Tags.** domain: `web` | class: `authz / profile object` | surface: `mutation` | precondition: `two-accounts` | idea: `object-id-trusted-from-client`

**Source.** https://hackerone.com/reports/1661113 | published 2022-08-06 | grade V

### WEB-07 - HackerOne: delete any campaign by campaign_id through a GraphQL mutation

**Scenario.** A campaign editor on hackerone.com sent a GraphQL mutation naming a campaign_id belonging to a different organization. The campaign was deleted.

**Idea.** The mutation took its authorization context from the page the user was on (the organization in the route) and resolved campaign_id globally. When a mutation takes both an org context and an object id, the object has to be checked against the org, not assumed to belong to it.

**Precondition.** An account with campaign access in any organization, and a campaign id from another.

**Why it was missed / what would have stopped it.** The report does not say why it was missed. The control that did not exist: scoping the campaign lookup to the organization the caller is authorized in.

**Tags.** domain: `web` | class: `authz / tenant boundary` | surface: `graphql` | precondition: `two-accounts` | idea: `object-id-trusted-from-client`

**Source.** https://hackerone.com/reports/1969141 | published 2023-05-02 | grade V

### WEB-08 - HackerOne: /bugs.json returned private report details for any organization_id

**Scenario.** A POST to /bugs.json with an organization_id and a one-character text_query returned private report details for that organization. The organization id was a number the researcher could vary, and the query matched any report containing the digit.

**Idea.** A search endpoint accepted the tenant as a request parameter and used it as the scope, so the tenant identifier became the authorization. The idea travels to every internal search or export endpoint that takes a workspace, org or account id.

**Precondition.** An account on the platform, and the target organization's numeric id (often published in programme pages).

**Why it was missed / what would have stopped it.** The report does not say why it was missed. The control that did not exist: deriving the organization from the caller's membership and ignoring the parameter.

**Tags.** domain: `web` | class: `authz / tenant boundary` | surface: `list-endpoint` | precondition: `one-account` | idea: `object-id-trusted-from-client`

**Source.** https://hackerone.com/reports/2487889 | published 2024-05-02 | grade V

### WEB-09 - TikTok Shop: the 'live' flag in Search Product returned suspended and inactive products

**Scenario.** The Search Product call in TikTok Shop Seller API carried a live parameter that the front end set. Sending it with the other value returned products that were inactive or suspended, which the UI never shows.

**Idea.** A client-supplied flag chose which dataset the query ran against, because 'live' is a UI concept that was never turned into an authorization concept. Where a boolean in a request selects a view, the server usually has a second dataset behind the same handler.

**Precondition.** A seller account with access to the search, and the parameter name from the front-end bundle.

**Why it was missed / what would have stopped it.** TikTok's summary says tampering with the parameter allowed access and that it was remediated; it does not name the control. The control that would have stopped it: deriving visibility from the caller's permissions rather than from a request flag.

**Tags.** domain: `web` | class: `authz / view selection` | surface: `list-endpoint` | precondition: `one-account` | idea: `feature-flag-parameter-flips-visibility`

**Source.** https://hackerone.com/reports/2295958 | published 2024-01-12 | grade V

### WEB-10 - Zomato: claim any unclaimed restaurant by getting the OTP on your own phone

**Scenario.** The auto-claim flow sent an OTP for a resId and a phone number, and the attacker asked for it against their own restaurant's resId and their own number. The verify call then carried that OTP with the victim restaurant's resId, and the attacker's email was mapped as owner of the victim listing.

**Idea.** The OTP proved control of the phone number in the request, and the resource id travelled separately, so the code was never bound to the thing being claimed. Any OTP flow where the request carries both the code and the object needs the pair bound at issue time.

**Precondition.** An account with a restaurant page and a phone number mapped to it, plus an unclaimed target listing.

**Why it was missed / what would have stopped it.** The report does not say why it was missed. The control that did not exist: issuing the code against (phone, resId) and verifying the pair, instead of verifying the code alone.

**Tags.** domain: `web` | class: `business logic / proof-of-control` | surface: `otp-flow` | precondition: `two-accounts` | idea: `verification-completes-without-the-secret`

**Source.** https://hackerone.com/reports/1330529 | published 2021-09-05 | grade V

### WEB-11 - Shopify: an undocumented fileCopy mutation let a no-permission staff account copy another store's files

**Scenario.** A staff member with no file permissions created a second store they controlled, then called an undocumented GraphQL fileCopy mutation naming a file from the first store. The file was copied into the store they controlled, which they could then read.

**Idea.** An internal mutation shipped without the permission check that the documented path enforced, because the permission model was applied to the UI's routes and not to the API surface. New or undocumented operations are where a permission model is thinnest.

**Precondition.** Two stores, one staff account on the first with no file permissions, and the operation name (from the JS bundle or from error messages).

**Why it was missed / what would have stopped it.** The report does not say what Shopify changed. The control that did not exist: the same permission check on the mutation that the upload UI performs.

**Tags.** domain: `web` | class: `authz / permission coverage` | surface: `graphql` | precondition: `two-accounts` | idea: `permission-model-does-not-cover-the-surface`

**Source.** https://hackerone.com/reports/981472 | published 2020-09-14 | grade V

### WEB-12 - HackerOne: the GraphQL 'nodes' field bypassed the defenses that 'edges' had

**Scenario.** After a backend migration to class-based GraphQL types, every connection exposed a nodes field by default. Querying nodes instead of edges returned confidential user data and programme metadata that the edges path had been hardened against.

**Idea.** A framework upgrade added a second accessor to every collection, and the authorization work had been done on the first one. When a serializer grows a new way to read the same objects, the checks that lived in the old path do not follow it.

**Precondition.** Any GraphQL endpoint that migrated to class-based types, and a connection type where edges are filtered.

**Why it was missed / what would have stopped it.** HackerOne's own account says the class-based implementation introduced nodes by default and that nodes did not leverage the defenses edges had. The control that did not exist: the same field-level authorization on the new accessor.

**Tags.** domain: `web` | class: `authz / serializer coverage` | surface: `graphql` | precondition: `one-account` | idea: `permission-model-does-not-cover-the-surface`

**Source.** https://hackerone.com/reports/489146 | published 2019-02-02 | grade V

### WEB-13 - GitHub: an app's scoped user-to-server token reached every Project V2 resource in the organization

**Scenario.** A GitHub App installed on an organization with narrowly scoped permissions used its user-to-server token against the Projects V2 GraphQL API. The token could read and modify most organization-level resources that are not tied to a repository, regardless of the scopes granted.

**Idea.** A newer API surface resolved permissions from the app installation rather than from the token's granted scopes. Every product that adds a second API generation has to re-implement scope enforcement there, and the new surface is the one nobody tests with a narrow token.

**Precondition.** An organization with a GitHub App installed, and a token minted with narrow scopes.

**Why it was missed / what would have stopped it.** GitHub's advisory describes an incorrect authorization vulnerability in GitHub Enterprise Server and does not explain the root cause beyond the missing scope enforcement. The control that did not exist: evaluating granted scopes on Projects V2 requests.

**Tags.** domain: `web` | class: `authz / scope enforcement` | surface: `graphql` | precondition: `one-account` | idea: `permission-model-does-not-cover-the-surface`

**Source.** https://hackerone.com/reports/1711938 | published 2022-09-26 | grade V


## Business logic and money

Money and state moved by numbers the client sends: an allowance that is never consumed, funds that are not held while a transfer is in flight, a price the client chooses, a quantity the server multiplies, a single-use value raced.

### BIZ-01 - Stripe: a fee-discount offer could be accepted thirty times, and the account carried $600,000 of fee-free processing

**Scenario.** Support applied a $20,000 fee discount to the finder's own account and the dashboard showed an accept prompt. The accept request is `/ajax/accept_fee_discount_offer` with an `fdo_` offer id. Sent thirty times, it applied thirty discounts. No race was needed: one request, one grant, every time.

**Idea.** An offer meant to be accepted once is applied once per request because acceptance never consumes the offer. Any endpoint that grants an allowance, a credit or a discount against a single-use offer id has this shape, and a client that can replay the request turns one offer into an unbounded allowance.

**Precondition.** One account, one offer id that account can see, and an accept endpoint that takes the id in the request.

**Why it was missed / what would have stopped it.** The report does not say what Stripe changed. The control that did not exist: the offer moving to a consumed state on first acceptance, with the grant written in the same transaction, so a second request finds nothing left to accept.

**Tags.** domain: `business logic` | class: `business logic / one-time allowance not consumed` | surface: `mutation` | precondition: `one-account` | idea: `one-time-allowance-not-consumed`

**Source.** https://hackerone.com/reports/1849626 | published 2023-01-28 | grade V

### BIZ-02 - Coinbase: a vault transfer in flight did not reserve the balance, so approving it took the account negative

**Scenario.** The finder moved bitcoin from the main wallet to a vault. While the transfer sat pending, the same balance could still be sent out to another address from the main wallet. Approving the pending transfer then took the balance negative: the same coins had been committed twice, once to the vault and once to the external address.

**Idea.** A pending transfer that does not move the amount into a held state leaves the balance spendable, so the account can commit the same funds twice and settle negative. Any two-step move - initiate, then approve or confirm - has this shape, because the check at step one and the debit at step two are separated by time the caller controls.

**Precondition.** One account with a two-step transfer between its own sub-accounts, and a second destination that can spend the same balance before the first transfer settles.

**Why it was missed / what would have stopped it.** The report carries no request, only the sequence and the negative balance, and Coinbase's triager could not reproduce a pending state on their own account. The control that did not exist: reserving the amount at initiation, so the available balance drops when the transfer is created rather than when it settles.

**Tags.** domain: `business logic` | class: `business logic / funds not reserved while in flight` | surface: `mutation` | precondition: `one-account` | idea: `pending-state-does-not-reserve-the-funds`

**Source.** https://hackerone.com/reports/94925 | published 2015-10-20 | grade V

### BIZ-03 - LinkedIn: the premium offer price could be tampered to IDR 0.00 at checkout

**Scenario.** Upgrading and claiming the Sales Navigator trial offer let the finder change the amount the checkout carried, and the subscription completed at IDR 0.00 against a listed price of IDR 7,022,061.82. The finder's own writeup is linked from the report; the report page carries LinkedIn's summary and the finder's summary, not the request.

**Idea.** The amount charged came from a value the client sends rather than from the offer the account is entitled to, so the client chose the price. Any purchase where the plan, the term or the currency travels with the request and the server does not re-derive the amount has this shape.

**Precondition.** One account, a purchasable plan with a trial or an offer, and a checkout step that carries the amount or the plan id.

**Why it was missed / what would have stopped it.** LinkedIn's summary says the pricing flow could be tampered with and that it is fixed; neither summary names the control. The control that did not exist: deriving the amount server-side from the offer id and the account's eligibility, and refusing a request whose amount does not match.

**Tags.** domain: `business logic` | class: `business logic / price from the client` | surface: `mutation` | precondition: `one-account` | idea: `quantity-or-amount-trusted`

**Source.** https://hackerone.com/reports/2131224 | published 2024-05-08 | grade V | programme summary only

### BIZ-04 - Upserve OLO: a negative quantity line item changed the order total

**Scenario.** An order was submitted with two ChickenBurgers at $12 and one BreadPudding at quantity -1. The server computed the total from the submitted quantities and accepted $18.70 for the order.

**Idea.** The total was arithmetic over client-supplied numbers with no sign or range check, so the client chose the price by choosing a quantity. Any place where the client sends a quantity, an amount or a count that the server multiplies into money has this shape.

**Precondition.** Any order or cart flow where item quantities are sent as numbers.

**Why it was missed / what would have stopped it.** The report does not say why it was missed. The control that did not exist: rejecting quantities below one, and recomputing the total server-side from the catalogue.

**Tags.** domain: `business logic` | class: `business logic / order arithmetic` | surface: `mutation` | precondition: `one-account` | idea: `quantity-or-amount-trusted`

**Source.** https://hackerone.com/reports/364843 | published 2018-06-11 | grade V

### BIZ-05 - Reverb: one gift card redeemed many times by racing the redeem endpoint

**Scenario.** A logged-in user bought a gift card and then sent the redemption request many times in parallel with Turbo Intruder. Several of the requests passed the 'is it redeemed' check before any of them wrote the redeemed flag, so the balance was credited repeatedly and spent.

**Idea.** A single-use value was read, checked and written without serialization, so concurrency turned one redemption into many. The same shape applies to coupon codes, invitation links, trial starts and refund allowances: anything with a used-flag.

**Precondition.** One account, one single-use code, and a redeem endpoint that can be hit concurrently.

**Why it was missed / what would have stopped it.** The report does not say what Reverb changed. The control that did not exist: an atomic conditional update (redeem where not yet redeemed) rather than read-check-write.

**Tags.** domain: `business logic` | class: `C33 single-use redemption raced` | surface: `mutation` | precondition: `one-account` | idea: `check-then-act-race`

**Source.** https://hackerone.com/reports/759247 | published 2019-12-16 | grade V

## Injection

*Domain tag: `web`*

### INJ-01 - data.gov: SQL injection through the User-Agent header of a CSV conversion endpoint

**Scenario.** A request to /dashboard/datagov/csv_to_json with a crafted User-Agent caused the database to sleep for a computed interval. The researcher confirmed time-based injection with arithmetic in the header and did not extract data.

**Idea.** A header that the application captures for logging or analytics reached a SQL query, because headers are not classified as input by the people who write the query. Any endpoint that stores request metadata in a database has this path.

**Precondition.** Any endpoint that writes request metadata (User-Agent, Referer, X-Forwarded-For) into a database.

**Why it was missed / what would have stopped it.** The report does not say why it was missed. The control that did not exist: parameterised queries on the logging path, and a length/character policy on captured headers.

**Tags.** domain: `web` | class: `injection / SQLi` | surface: `log-pipeline` | precondition: `nothing` | idea: `request-value-reaches-a-query`

**Source.** https://hackerone.com/reports/297478 | published 2017-12-13 | grade V

### INJ-02 - Valve: blind SQL injection in an array parameter, past the WAF

**Scenario.** The countryFilter[] parameter on a partner reporting page (report_xml.php) was concatenated into a query. Splitting the payload across the array elements got it past the Akamai WAF, and the injection read SQL data from a single backing database.

**Idea.** An array parameter is joined server-side and matched by a WAF as separate strings, so the payload never appears whole to the filter. Wherever a parameter accepts name[] and the framework turns it into a list, the WAF sees the pieces and the query sees the whole.

**Precondition.** A parameter that accepts array syntax, and any WAF in front of it.

**Why it was missed / what would have stopped it.** Valve's summary says the parameter was unvalidated; the report does not say what changed. The control that did not exist: parameterised queries, since the WAF is a compensating control that array syntax defeats.

**Tags.** domain: `web` | class: `injection / SQLi` | surface: `list-endpoint` | precondition: `one-account` | idea: `request-value-reaches-a-query`

**Source.** https://hackerone.com/reports/383127 | published 2018-07-18 | grade V

### INJ-03 - A SaaS customer list: the OData $filter parameter let the caller choose the Mongo operator

**Scenario.** The /api/<client>/Customers endpoint took an OData $filter string and evaluated it against MongoDB. Removing the caller's own constraints worked, and then replacing the eq operator with other operators returned other customers' records.

**Idea.** A filter language that accepts operators is a query language, and the client is writing the query. The developers thought they had a search feature with a fixed comparison; the parser passed the operator through.

**Precondition.** An endpoint that accepts a filter or query expression in a documented syntax (OData, RSQL, Mongo-style JSON).

**Why it was missed / what would have stopped it.** The writeup does not say what the vendor changed. The control that did not exist: an allowlist of fields and a fixed comparison, with the tenant constraint added server-side after parsing.

**Tags.** domain: `web` | class: `injection / NoSQLi` | surface: `list-endpoint` | precondition: `one-account` | idea: `filter-language-is-a-query-language`

**Source.** https://kuldeep.io/posts/nosql-injection-in-plain-sight/ | published 2022-04-04 | grade V

### INJ-04 - Semrush: XXE in the Site Audit sitemap parser read files and listed directories

**Scenario.** The Site Audit feature accepted a URL for a sitemap.xml, downloaded it and parsed it with a Java XML processor. A sitemap containing an external DTD caused the parser to resolve entities, and the audit output exposed file and directory contents from the server.

**Idea.** The application fetches a document it did not write and hands it to an XML parser with default entity resolution, so the document chooses what the server reads next. Any feature that ingests XML from a URL the user supplies has this path.

**Precondition.** A feature that fetches and parses XML (sitemap, RSS, SOAP, SAML metadata, DOCX/XLSX) from a user-supplied location.

**Why it was missed / what would have stopped it.** The report does not say why it was missed. The control that did not exist: disabling external entity resolution and DTDs on the parser used for user-supplied documents.

**Tags.** domain: `web` | class: `injection / XXE` | surface: `url-fetch` | precondition: `one-account` | idea: `parser-resolves-entities-in-untrusted-document`

**Source.** https://hackerone.com/reports/312543 | published 2018-02-05 | grade V

### INJ-05 - Rockstar Games: PHP unserialize on user input reached arbitrary function invocation

**Scenario.** A user-controlled value on www.rockstargames.com was passed to unserialize(). A crafted serialized object invoked PHP functions, and the researcher demonstrated running arbitrary ones.

**Idea.** Deserializing attacker-supplied data gives the attacker the object graph, and every magic method on the way becomes a step in a chain. The mitigating factor the site relied on (most dangerous functions disabled) is a blocklist, and a blocklist is the wrong control for a code path that can call anything.

**Precondition.** Any endpoint that accepts serialized data, a cookie or a cache value in a language with magic methods (PHP, Java, Python pickle, .NET).

**Why it was missed / what would have stopped it.** Rockstar's summary says it secured the input method and disabled all PHP functions except those needed to run the site. That is the fix it chose, and it is a blocklist: the report does not say why the input reached unserialize.

**Tags.** domain: `web` | class: `injection / insecure deserialization` | surface: `detail-endpoint` | precondition: `nothing` | idea: `deserialization-gives-the-attacker-the-object-graph`

**Source.** https://hackerone.com/reports/210741 | published 2017-03-09 | grade V

### INJ-06 - Uber: the profile name was rendered into an email template, so the name executed

**Scenario.** Changing a rider's profile name to {{ '7'*7 }} produced an 'account information updated' email whose body showed 7777777 where the name should be. The name was being rendered by the Jinja2 template engine as template source, so expression evaluation reached the server.

**Idea.** A value is stored in one place and rendered in another, and the second place treats it as template source rather than data. The test is cheap and travels: put an arithmetic expression in every field that ends up in an email, a PDF or a notification, and see whether it is evaluated.

**Precondition.** Any field that is rendered later into an email, PDF, notification or report template.

**Why it was missed / what would have stopped it.** The report does not say what Uber changed. The control that did not exist: rendering the name as a value in the template rather than concatenating it into template source.

**Tags.** domain: `web` | class: `injection / SSTI` | surface: `email-template` | precondition: `one-account` | idea: `a-later-layer-interprets-the-value`

**Source.** https://hackerone.com/reports/125980 | published 2016-03-25 | grade V

### INJ-07 - Mozilla Taskcluster: a GraphQL filter argument compiled into JavaScript in the server process

**Scenario.** The public /graphql endpoint accepted a filter argument as free-form JSON, which the server passed to the sift library. sift 17.1.3 compiles a $where string with new Function, so an unauthenticated caller ran arbitrary JavaScript inside the web-server's Node.js process.

**Idea.** A filter library that supports $where turns data into code, and the schema validation around it validates shape, not effect. Any dependency that can compile a string (sift, mongo $where, JSONPath expressions, template helpers) is a code-execution primitive when the client controls the string.

**Precondition.** A GraphQL or REST endpoint that accepts a JSON filter, and a filter library version that supports $where or equivalent.

**Why it was missed / what would have stopped it.** The report does not say why it was missed. The control that did not exist: rejecting $where (and any string-compiled operator) in the filter, or running the filter in a context without process access.

**Tags.** domain: `web` | class: `injection / code-in-data` | surface: `graphql` | precondition: `nothing` | idea: `a-later-layer-interprets-the-value`

**Source.** https://hackerone.com/reports/3782701 | published 2026-06-04 | grade V

### INJ-08 - GitLab: a ref parameter became a git flag and wrote a file the server would execute

**Scenario.** The wiki_blobs scope of the Search API passed the ref parameter into a git command line. Sending ref=--output=/tmp/file made git write its output to that path, which the researcher then turned into remote code execution.

**Idea.** A user value was placed where a leading dash is read as a flag, so the value chose the command's behaviour instead of its data. Any wrapper around git, ffmpeg, curl, tar or rsync that passes a user value as a bare argument has this shape.

**Precondition.** A feature that passes a user value to a command-line tool as an argument rather than as data after --.

**Why it was missed / what would have stopped it.** The report does not say why it was missed. The control that did not exist: passing the ref after --, and validating it against the ref grammar rather than accepting any string.

**Tags.** domain: `web` | class: `injection / argument injection` | surface: `cli-argument` | precondition: `one-account` | idea: `argument-injection-into-cli`

**Source.** https://hackerone.com/reports/658013 | published 2019-07-24 | grade V

### INJ-09 - GitLab: a wiki page chose the markdown renderer's options and got code execution

**Scenario.** A wiki page with an .rmd extension was rendered through GitHub::Markup and Kramdown. The page content supplied inline Kramdown options, including unsafe ones, which let the renderer run code on the server.

**Idea.** The document being rendered supplied the renderer's configuration, so the untrusted input was not only the text but the options applied to it. Any pipeline where document content can set parser options (Kramdown, Pandoc, LaTeX, Jekyll front matter) is the same shape.

**Precondition.** A rendering pipeline for user-supplied documents where options can be set inside the document.

**Why it was missed / what would have stopped it.** The report does not say why it was missed. The control that did not exist: ignoring in-document options and fixing the renderer configuration server-side.

**Tags.** domain: `web` | class: `injection / renderer configuration` | surface: `file-upload` | precondition: `one-account` | idea: `a-later-layer-interprets-the-value`

**Source.** https://hackerone.com/reports/1125425 | published 2021-03-14 | grade V

### INJ-10 - Shopify Kit: a bulk customer update accepted a PostScript file as an image and executed it

**Scenario.** The bulk customer update in Kit did not validate the file type of uploaded images. The pipeline used ImageMagick without disabling Ghostscript, so a PostScript file uploaded as an image ran commands on the server.

**Idea.** The upload path validates by extension or by trust and then hands the bytes to a decoder that understands more formats than the validator does. Image and document pipelines are chains of parsers, and the deepest one decides what the file is.

**Precondition.** Any upload that is processed by ImageMagick, Ghostscript, ExifTool, ffmpeg, LibreOffice or a PDF library.

**Why it was missed / what would have stopped it.** Shopify says it remediated within hours and verified the fix; the report does not describe the code change. The control that did not exist: content-type validation plus an ImageMagick policy that disables PS/EPS/PDF.

**Tags.** domain: `web` | class: `injection / parser delegation` | surface: `file-upload` | precondition: `one-account` | idea: `third-party-parser-decides-what-the-file-is`

**Source.** https://hackerone.com/reports/422944 | published 2018-10-12 | grade V

### INJ-11 - Semrush: logo upload reached Ghostscript and returned a reverse shell

**Scenario.** The report constructor's logo upload passed the file to an unpatched ImageMagick. A PostScript payload saved as test.jpg used the %pipe% output device to run bash and connect back to the researcher's listener.

**Idea.** The same delegation bug as any image pipeline, but the payload shows the specific gadget: Ghostscript's %pipe% device turns a document into a command. When a target processes images, the question is which formats its delegate still accepts.

**Precondition.** An upload processed by ImageMagick, and a policy.xml that still allows PS, EPS, PDF or XPS.

**Why it was missed / what would have stopped it.** The report notes the ImageMagick version was not properly patched and cites the policy.xml guidance to disable PS/EPS/PDF/XPS. The control that did not exist: the policy that removes those formats from the delegate.

**Tags.** domain: `web` | class: `injection / parser delegation` | surface: `file-upload` | precondition: `one-account` | idea: `third-party-parser-decides-what-the-file-is`

**Source.** https://hackerone.com/reports/403417 | published 2018-08-31 | grade V

### INJ-12 - CS Money: the filename of an image sent to support chat became stored XSS for every user

**Scenario.** A user uploaded an image to the support chat with a script in the filename. The filename was rendered into the support interface, so the script ran in the staff session, and support replies carrying the same image ran it in every user's session.

**Idea.** The filename is attacker-controlled text that lands in an HTML context, and nobody treats it as input because the file itself is the payload in their mental model. Every place a filename, a title or a display name is rendered back is an HTML sink.

**Precondition.** Any upload or import where the name of the object is shown back to another user or to staff.

**Why it was missed / what would have stopped it.** The report does not say what the vendor changed. The control that did not exist: escaping the filename on render, and a CSP that would have stopped the script even so.

**Tags.** domain: `web` | class: `injection / XSS` | surface: `file-upload` | precondition: `one-account` | idea: `text-lands-in-an-html-context`

**Source.** https://hackerone.com/reports/1010466 | published 2020-10-17 | grade V

### INJ-13 - GitLab: a wiki page slug of javascript: became the href of a hierarchical link

**Scenario.** A user created a wiki page whose slug was javascript: and whose body contained a hierarchical markdown link. The generated link used the slug as its target, so clicking it ran script in the GitLab origin.

**Idea.** A value that is validated as a name in one context (a page slug) is reused as a URL in another, and the scheme check exists in neither. Identifiers that become links are a recurring place for this: slugs, usernames, team names, filenames.

**Precondition.** Any feature where a user-chosen name becomes part of a link or an href.

**Why it was missed / what would have stopped it.** The report does not say why it was missed. The control that did not exist: scheme allowlisting on the generated href, and rejecting javascript: in slugs.

**Tags.** domain: `web` | class: `injection / XSS` | surface: `detail-endpoint` | precondition: `one-account` | idea: `text-lands-in-an-html-context`

**Source.** https://hackerone.com/reports/526325 | published 2019-04-04 | grade V

### INJ-14 - CS:GO: a kick message rendered raw HTML in the game UI and reached code execution

**Scenario.** A lobby chat message of a certain type was rendered as raw HTML by Panorama, the UI framework in Counter-Strike: Global Offensive. A crafted kick or disconnect message ran script in the client, and the researcher escalated it to remote code execution.

**Idea.** A game or desktop UI embeds a browser engine and then passes protocol messages into it as markup, so a chat message becomes script in a context with more privileges than a web page. Any client with an embedded web view and a message type that carries HTML has this shape.

**Precondition.** A client with an embedded web view (Panorama, CEF, Electron, WebView) and a server or peer message that is rendered as HTML.

**Why it was missed / what would have stopped it.** The report does not say what Valve changed. The control that did not exist: treating the message as text, and removing the privileged bindings from the view that renders chat.

**Tags.** domain: `web` | class: `injection / XSS to native` | surface: `browser` | precondition: `nothing` | idea: `text-lands-in-an-html-context`

**Source.** https://hackerone.com/reports/631956 | published 2019-06-29 | grade V

## SSRF and request forgery

*Domain tag: `web`*

### SSRF-01 - GitLab: a Note's remote_attachment_url during project import fetched any URL

**Scenario.** Project import accepted a Note whose remote_attachment_url pointed anywhere. CarrierWave's remote_attachment_url= downloaded it server-side, and the import path did not strip the attribute before saving.

**Idea.** A model attribute that fetches a URL was reachable through an import format, so the SSRF surface was the importer rather than any UI field. Every importer (project import, CSV, JSON, backup restore) re-exposes attributes that the UI never offers.

**Precondition.** An import feature that accepts a serialised object graph, and a model with a remote-* attribute.

**Why it was missed / what would have stopped it.** GitLab paid $10,000; the report does not describe the code change. The control that did not exist: removing remote-* attributes in the import cleaner, which already removed other attributes.

**Tags.** domain: `web` | class: `ssrf / importer surface` | surface: `url-fetch` | precondition: `one-account` | idea: `server-fetches-a-url-the-caller-chose`

**Source.** https://hackerone.com/reports/826361 | published 2020-03-22 | grade V

### SSRF-02 - GitLab: the SSRF blocker resolved the name once and the request resolved it again

**Scenario.** GitLab's UrlBlocker validated a hostname by resolving it and checking the address was not local. The actual request then resolved the same hostname again, so a domain the attacker controlled could answer with a public address for the check and 127.0.0.1 for the request.

**Idea.** A validator that resolves a name and a client that resolves it again are two lookups, and the attacker controls the answer to both. Validation has to happen on the address that is used, or the connection has to be pinned to the address that was checked.

**Precondition.** Any SSRF protection implemented as a pre-flight DNS check in front of an HTTP client.

**Why it was missed / what would have stopped it.** The report points at the validate function in url_blocker.rb. The control that did not exist: pinning the resolved address for the request, or blocking at the network layer.

**Tags.** domain: `web` | class: `ssrf / TOCTOU on resolution` | surface: `url-fetch` | precondition: `one-account` | idea: `validator-resolves-then-client-resolves-again`

**Source.** https://hackerone.com/reports/632101 | published 2019-06-29 | grade V

### SSRF-03 - Reddit's Matrix homeserver: preview_url reached internal services

**Scenario.** The Matrix media endpoint at matrix.redditspace.com/_matrix/media/r0/preview_url/?url= fetched whatever URL it was given. Internal service names and their IPs came back in the response, which is a partially blind SSRF rather than a full read.

**Idea.** A link-preview feature is an HTTP client driven by the caller, and even when the body is not returned, the error text and the timing name internal hosts. Preview, unfurl, screenshot, PDF and avatar-import features are the same primitive with different output channels.

**Precondition.** Any endpoint that previews, unfurls, screenshots or imports a URL.

**Why it was missed / what would have stopped it.** Reddit's summary says the endpoint should not have been able to query internal services and that a fix was implemented. The control that did not exist: an egress policy or allowlist on the preview fetcher.

**Tags.** domain: `web` | class: `ssrf / link preview` | surface: `url-fetch` | precondition: `one-account` | idea: `server-fetches-a-url-the-caller-chose`

**Source.** https://hackerone.com/reports/1960765 | published 2023-04-24 | grade V

### SSRF-04 - HackerOne: the webhook URL was fetched without an egress boundary

**Scenario.** A webhook configured on hackerone.com was delivered to an address of the researcher's choosing, and the request reached internal services from the application's network. HackerOne paid $2,500 and fixed the delivery path.

**Idea.** A webhook is a stored URL that the server fetches later, on its own schedule, from its own network. Because the fetch is asynchronous and repeated, an attacker gets a retrying probe of the internal network rather than a single request.

**Precondition.** Any webhook, callback, notification or integration URL that the platform stores and calls.

**Why it was missed / what would have stopped it.** The report does not say what the fix was. The control that did not exist: resolving and blocking internal ranges at delivery time, with redirects followed manually.

**Tags.** domain: `web` | class: `ssrf / stored callback` | surface: `webhook` | precondition: `one-account` | idea: `server-fetches-a-url-the-caller-chose`

**Source.** https://hackerone.com/reports/2301565 | published 2024-01-02 | grade V

### SSRF-05 - GitLab: the Host header chose where the Jira OAuth token request went

**Scenario.** POST /-/jira/login/oauth/callback read the Host header and used it to build the URL for the token exchange. An unauthenticated request with Host set to an internal host made GitLab send the request there.

**Idea.** The request's own Host header became a URL component, so the caller chose the destination without any URL parameter at all. Any code that builds an absolute URL from Host, X-Forwarded-Host or a forwarded prefix is a request-forgery primitive.

**Precondition.** An endpoint that builds an outbound URL from the incoming Host or X-Forwarded-Host header.

**Why it was missed / what would have stopped it.** The report does not say why it was missed. The control that did not exist: a configured base URL for outbound OAuth calls instead of one derived from the request.

**Tags.** domain: `web` | class: `ssrf / header-derived URL` | surface: `oauth-callback` | precondition: `nothing` | idea: `host-header-becomes-destination`

**Source.** https://hackerone.com/reports/398799 | published 2018-08-24 | grade V

## Authentication and session

*Domain tag: `web`*

### AUTH-01 - GitLab: the OAuth flow let an unverified email through, and third parties signed in as that address

**Scenario.** GitLab required a validated email before an OAuth grant, but the requirement was bypassable. Relying parties took the email from the grant as proof of ownership, so an attacker could obtain an OAuth identity for an address they did not control and take over accounts there.

**Idea.** The identity provider's own gate was bypassable, and every relying party that trusted the email claim inherited the gap. When a platform is an identity provider, its weakest verification path sets the security of everyone who federates with it.

**Precondition.** An OAuth or OIDC provider that offers an email claim, and a relying party that matches accounts by it.

**Why it was missed / what would have stopped it.** The report does not say what GitLab changed. The control that did not exist: refusing to issue a grant for an unverified address, and marking the claim as unverified for relying parties.

**Tags.** domain: `web` | class: `authn / claim trust` | surface: `oauth-callback` | precondition: `one-account` | idea: `unverified-claim-trusted-by-relying-parties`

**Source.** https://hackerone.com/reports/922456 | published 2020-07-13 | grade V

### AUTH-02 - Semrush: an IDN homograph passed redirect_uri validation and leaked access tokens

**Scenario.** Semrush validated the OAuth redirect_uri by string comparison, and a domain using lookalike Unicode characters passed. The authorization response went to the attacker's lookalike host and carried the user's access token.

**Idea.** Redirect validation compared the name as text, and text has homographs, so the comparison and the browser's interpretation disagreed. Any allowlist that compares hostnames as strings without normalising and without exact-match on the parsed host has this gap.

**Precondition.** An OAuth client with a redirect_uri allowlist, and a registrable lookalike domain.

**Why it was missed / what would have stopped it.** The report does not say what Semrush changed. The control that did not exist: parsing the URI and comparing the ASCII host exactly, with punycode normalisation.

**Tags.** domain: `web` | class: `authn / redirect validation` | surface: `oauth-callback` | precondition: `one-account` | idea: `redirect-validation-loses-to-a-parser`

**Source.** https://hackerone.com/reports/861940 | published 2020-04-29 | grade V

### AUTH-03 - pixiv: path traversal in redirect_uri sent the authorization code to another host

**Scenario.** The authorize endpoint at oauth.secure.pixiv.net accepted a redirect_uri whose path could traverse, so the callback resolved to a different host while still passing validation. The victim's authorization code was delivered to the attacker.

**Idea.** The validator checked the string and the client resolved the path, so a traversal in the path component moved the destination. Redirect validation has to normalise the path before comparing, and compare the origin after resolution.

**Precondition.** An OAuth authorize endpoint that accepts a redirect_uri with a path.

**Why it was missed / what would have stopped it.** The report does not say what pixiv changed. The control that did not exist: exact match against registered URIs after normalisation.

**Tags.** domain: `web` | class: `authn / redirect validation` | surface: `oauth-callback` | precondition: `one-account` | idea: `redirect-validation-loses-to-a-parser`

**Source.** https://hackerone.com/reports/1861974 | published 2023-02-04 | grade V

### AUTH-04 - Shopify Stocky: access was granted at the start of the OAuth flow instead of the end

**Scenario.** A staff member without the Apps permission opened the Stocky app. Stocky's OAuth code granted access when the flow began rather than when it completed, so a user who never finished the flow still had a session, which was a full authentication bypass for the app.

**Idea.** The authorization decision was made at the wrong point in a multi-step flow, so an uncompleted flow still produced access. Any flow with a begin and an end has this question: which step issues the session, and can the later steps be skipped.

**Precondition.** An OAuth or SSO flow whose callback is not the only way to obtain a session.

**Why it was missed / what would have stopped it.** Shopify says the bug was in Stocky's OAuth code and that it deployed a fix within an hour of validation. The control that did not exist: issuing the session only on a validated callback.

**Tags.** domain: `web` | class: `authn / flow ordering` | surface: `oauth-callback` | precondition: `one-account` | idea: `session-issued-before-the-flow-completes`

**Source.** https://hackerone.com/reports/740989 | published 2019-11-27 | grade V

### AUTH-05 - HackerOne: parallel 2FA reset requests survived a cancellation

**Scenario.** The 2FA reset process accepted many reset requests in parallel, each sending its own notification. Cancelling one left the others active, and after 24 hours a remaining request removed the victim's 2FA.

**Idea.** A cancellation applied to one record in a set the attacker created, and the security decision was made per record rather than per account. Any flow with a pending request and a cancel button has to ask what else is pending.

**Precondition.** A multi-step reset or recovery flow that allows more than one pending request.

**Why it was missed / what would have stopped it.** HackerOne's summary describes the race and the 24-hour window. The control that did not exist: one active request per account, and cancellation invalidating all of them.

**Tags.** domain: `web` | class: `authn / recovery flow` | surface: `password-reset` | precondition: `one-account` | idea: `check-then-act-race`

**Source.** https://hackerone.com/reports/2598548 | published 2024-07-18 | grade V

### AUTH-06 - hover.com: leaving the code parameter out of the signup request completed registration

**Scenario.** The signup request carried an OTP code parameter. Omitting the parameter entirely made the backend skip verification, complete the registration and return a valid session for any email address.

**Idea.** A missing field is not the same as a wrong one, and the check only handled the wrong case. Validation that runs 'if present' is absent, and the cheapest test is to delete the field rather than to guess a value.

**Precondition.** Any verification step whose input is optional in the request schema.

**Why it was missed / what would have stopped it.** The report does not say what Tucows changed. The control that did not exist: requiring the parameter and failing closed when it is absent.

**Tags.** domain: `web` | class: `authn / verification bypass` | surface: `otp-flow` | precondition: `nothing` | idea: `verification-completes-without-the-secret`

**Source.** https://hackerone.com/reports/3255473 | published 2025-07-16 | grade V

### AUTH-07 - GitLab: an array in the password reset email field sent the reset link to the attacker

**Scenario.** The password reset form took user[email] as a string. Converting the body to JSON and sending an array of two addresses made GitLab send the reset link to both the victim and the attacker, so the attacker could set the victim's password without any interaction.

**Idea.** The same parameter accepted a different type, and the code that built the mail used the value without checking its shape. Type juggling on a security-critical parameter is a whole family: array where a string is expected, object where a scalar is expected.

**Precondition.** A JSON or form body where a security-relevant field is not type-validated.

**Why it was missed / what would have stopped it.** GitLab paid $35,000; the report does not describe the fix. The control that did not exist: coercing the field to a single string and rejecting arrays.

**Tags.** domain: `web` | class: `authn / parameter type` | surface: `password-reset` | precondition: `nothing` | idea: `verification-completes-without-the-secret`

**Source.** https://hackerone.com/reports/2293343 | published 2023-12-20 | grade V

### AUTH-08 - Flickr: the login flow authenticated on an identity claim that was never meant for authentication

**Scenario.** Flickr's login used AWS Cognito and read a claim from the OpenID Connect response to decide which account to sign in. The claim was not verified and was not intended for authentication, so a researcher could assemble a login for any Flickr account without user interaction.

**Idea.** An identity provider returns several claims, and only some are verified and intended for authentication; picking the wrong one hands the decision to the attacker. The travelling question is which claim the application keys the account on, and whether that claim was ever verified.

**Precondition.** A login built on an OIDC or OAuth response where the account key is a claim other than the verified subject identifier.

**Why it was missed / what would have stopped it.** The write-up attributes it to configuration issues and OIDC violations and says a preliminary fix landed the day it was reported; it does not describe the code change. The control that did not exist: keying the account on the verified subject and refusing unverified claims.

**Tags.** domain: `web` | class: `authn / claim trust` | surface: `token-endpoint` | precondition: `one-account` | idea: `unverified-claim-trusted-by-relying-parties`

**Source.** https://security.lauritz-holtmann.de/advisories/flickr-account-takeover/ | published 2021-12-17 | grade V

### AUTH-09 - Reddit: switching the Apple sign-in response mode put tokens in the URL fragment, where a sibling origin read them

**Scenario.** The attacker set a state value from their own browser and sent the victim a page whose iframe loaded www.redditmedia.com. That page rewrote the Apple sign-in link with the attacker's state, changed response_type to code+id_token and response_mode to fragment, and the tokens landed in reddit.com's URL fragment where the same-origin iframe read them out of window.name.

**Idea.** The client only expected one response mode, and the identity provider offered others that put tokens somewhere the client did not guard. Any OAuth client that supports a postMessage or form_post mode has to check which other modes its provider will honour.

**Precondition.** An OAuth client registered with an identity provider that supports several response modes.

**Why it was missed / what would have stopped it.** The report does not say what Reddit changed. The control that did not exist: restricting the allowed response_type and response_mode server-side, and removing the window.name leak in the sandbox origin.

**Tags.** domain: `web` | class: `authn / response mode` | surface: `oauth-callback` | precondition: `nothing` | idea: `redirect-validation-loses-to-a-parser`

**Source.** https://hackerone.com/reports/1567186 | published 2022-05-12 | grade V

### AUTH-10 - HackerOne: a session cookie disclosed by human error gave access to a security analyst's account

**Scenario.** A HackerOne security analyst's session cookie was disclosed through a human error, and a community member used it to access the analyst's HackerOne account. HackerOne revoked the cookie about two hours later after the report.

**Idea.** The credential was valid and long-lived, and possession was enough; the second factor was the person, not the token. Session tokens that survive a disclosure are the reason a session should be bound to something the attacker does not have.

**Precondition.** A session cookie without binding to device, IP range or a re-authentication step for sensitive actions.

**Why it was missed / what would have stopped it.** HackerOne's incident report describes the disclosure and the revocation and does not say what control failed beyond human error. The control that did not exist: a short session lifetime or re-authentication for sensitive actions.

**Tags.** domain: `web` | class: `authn / session lifetime` | surface: `session-cookie` | precondition: `needs-object` | idea: `bearer-session-token-is-enough`

**Source.** https://hackerone.com/reports/745324 | published 2019-11-25 | grade O

## Cloud and metadata

*Domain tag: `cloud`*

### CLOUD-01 - ChaosDB: the Cosmos DB notebook container escalated into other customers' notebooks and their primary keys

**Scenario.** Azure Cosmos DB enabled a Jupyter Notebook feature by default, and the notebook container ran with a wire protocol that allowed privilege escalation into other customers' notebook containers. From there the researchers harvested Cosmos DB primary keys and used them for full read/write/delete access to customer databases over the internet.

**Idea.** A managed service ran customer workloads in a shared container estate with a control channel that did not scope the caller to its own tenant. In managed platforms the interesting boundary is not the customer's code but the platform's own management channel, and it is reachable from inside.

**Precondition.** A managed service that runs user code or notebooks, and a management or extension channel the workload can reach.

**Why it was missed / what would have stopped it.** Wiz's account says Microsoft disabled the notebook feature within 48 hours and notified over 30% of customers to rotate keys. The control that did not exist: tenant scoping on the notebook's internal control channel.

**Tags.** domain: `cloud` | class: `cloud / tenant isolation` | surface: `metadata-service` | precondition: `one-account` | idea: `control-plane-reachable-from-the-workload`

**Source.** https://www.wiz.io/blog/chaosdb-how-we-hacked-thousands-of-azure-customers-databases | published 2021-08-26 | grade V

### CLOUD-02 - Snapchat: an unauthenticated Kubernetes API on the internet ran jobs as cluster-admin

**Scenario.** A worldwide Kubernetes scan found one of Snapchat's internal clusters exposing its API endpoint without authorization. The researcher ran arbitrary jobs as cluster-admin and reached credentials with access to a significant number of internal instances.

**Idea.** A control plane left reachable on the internet is an authenticated-as-root API, and the discovery method (scanning for the API, not the application) is what made it findable. Cloud control planes are in scope of recon even when no application references them.

**Precondition.** A Kubernetes API, Docker daemon, etcd or cloud metadata endpoint reachable from the internet.

**Why it was missed / what would have stopped it.** Snapchat's summary describes the exposure and does not say how it happened. The control that did not exist: network policy or authentication on the API server, plus an inventory of clusters that answer publicly.

**Tags.** domain: `cloud` | class: `cloud / control plane exposure` | surface: `k8s-api` | precondition: `nothing` | idea: `control-plane-reachable-from-the-workload`

**Source.** https://hackerone.com/reports/455645 | published 2018-12-04 | grade V

### CLOUD-03 - Shopify Exchange: the screenshot service reached the metadata service and root on a whole subset

**Scenario.** The screenshotting functionality in Shopify Exchange fetched a URL the researcher supplied, and from there reached the instance metadata service. The researcher gained root access to any container in one infrastructure subset; Shopify then deployed a metadata concealment proxy across all of them.

**Idea.** The impact came from the link between a request-forgery primitive and the metadata endpoint, and the fix was at the layer that made the link work rather than at the feature. When a request-forgery bug is found, the question is what the instance's own credentials are worth, not only what the URL returned.

**Precondition.** An SSRF in a workload that runs with an instance role or a service account.

**Why it was missed / what would have stopped it.** Shopify says it disabled the service within an hour and deployed a metadata concealment proxy so metadata information was not reachable. The control that did not exist: the proxy, and the network policy behind it.

**Tags.** domain: `cloud` | class: `cloud / metadata` | surface: `url-fetch` | precondition: `one-account` | idea: `server-fetches-a-url-the-caller-chose`

**Source.** https://hackerone.com/reports/341876 | published 2018-04-22 | grade V

### CLOUD-04 - Snapchat Ads: DNS rebinding from a researcher page reached the Google metadata service and minted tokens

**Scenario.** The ads site rendered a webpage the researcher supplied in a headless Chrome instance. The page used DNS rebinding to reach the Google metadata service from inside the instance, and the researchers minted tokens for the service account assigned to that instance.

**Idea.** The browser was inside the trust boundary and the attacker controlled what it loaded, so the metadata service was reachable as if from the instance itself. Any server-side rendering, screenshot, PDF or preview job that loads attacker content has the metadata endpoint one fetch away.

**Precondition.** A rendering or preview service that loads attacker-controlled pages, and a workload with a cloud identity.

**Why it was missed / what would have stopped it.** Snapchat's summary describes the technique and does not say what changed. The control that did not exist: blocking metadata addresses from the renderer, or running it without an instance identity.

**Tags.** domain: `cloud` | class: `cloud / metadata` | surface: `url-fetch` | precondition: `one-account` | idea: `headless-browser-inside-the-trust-boundary`

**Source.** https://hackerone.com/reports/530974 | published 2019-04-08 | grade V

### CLOUD-05 - HackerOne: an img tag in a report template made the PDF renderer fetch AWS credentials

**Scenario.** The analytics report generator accepted a template element that was not sanitised, and the error message for a missing template echoed the template name. An img tag placed there was fetched by the HTML-to-PDF library, which reached the AWS metadata service and returned temporary credentials.

**Idea.** The forgery was in the render path of a document generator, and the output channel was an error message that reflected the input. The bug is not the img tag; it is that a value the caller controlled was rendered into HTML that a fetcher then read.

**Precondition.** Any HTML-to-PDF, HTML-to-image or email-preview service that renders attacker-influenced markup.

**Why it was missed / what would have stopped it.** HackerOne's own write-up says element[:template] was not properly sanitised in the error message and shows the diff that stops echoing it, plus regression tests. The control that did not exist: not reflecting the template name, and no metadata proxy in front of the renderer.

**Tags.** domain: `cloud` | class: `cloud / metadata` | surface: `pdf-render` | precondition: `one-account` | idea: `server-fetches-a-url-the-caller-chose`

**Source.** https://hackerone.com/reports/2262382 | published 2023-11-27 | grade V

### CLOUD-06 - Evernote: a base64 path parameter became both a full-read SSRF and a file:// read

**Scenario.** The /ro/<base64>/<n>.js endpoint was meant to take a path, and it accepted a full URL in the same base64 slot. Pointing it at an internal address returned the response, and pointing it at file:/// returned local files, including the instance's AWS metadata.

**Idea.** A parameter that takes 'a path' is a scheme decision, and base64 makes it look opaque to everyone reading the code. Encoding does not validate: decode the value and ask what scheme it carries.

**Precondition.** Any parameter that is base64, hex or otherwise encoded and then used as a path or URL.

**Why it was missed / what would have stopped it.** The report does not say why it was missed. The control that did not exist: resolving the decoded value as a path under a fixed root, and refusing any scheme.

**Tags.** domain: `cloud` | class: `cloud / metadata` | surface: `url-fetch` | precondition: `nothing` | idea: `server-fetches-a-url-the-caller-chose`

**Source.** https://hackerone.com/reports/1189367 | published 2021-05-09 | grade V

## Mobile and API

*Domain tag: `mobile / api`*

### MOB-01 - Android: an exported activity handed out URI permissions to a provider the app could read

**Scenario.** An exported activity passed an Intent back through setResult with FLAG_GRANT_READ_URI_PERMISSION set, and the app's own provider was declared with grantUriPermissions=true. Any app on the device could receive that Intent and read the provider's data, and in the TikTok case the researcher escalated it to code execution.

**Idea.** A permission grant travelled with an Intent that the attacker could receive, so the app lent its own access to whoever asked. The same shape covers exported components, implicit intents, PendingIntents and FileProviders: the question is who else can receive the object carrying the grant.

**Precondition.** An app with an exported activity or a PendingIntent and a provider or file it can read.

**Why it was missed / what would have stopped it.** Oversecured's write-up is a class analysis and does not say what each vendor changed. The control that did not exist: not exporting the activity, and setting grantUriPermissions only on the specific URIs needed.

**Tags.** domain: `mobile / api` | class: `mobile / component exposure` | surface: `content-provider` | precondition: `nothing` | idea: `grant-travels-with-a-receivable-object`

**Source.** https://oversecured.com/blog/gaining-access-to-arbitrary-content-providers | published 2021-01-15 | grade V

### MOB-02 - Android: intent:// URLs inside a WebView launched non-exported activities, and deep-link callbacks carried the tokens

**Scenario.** An app parsed deep-link URLs with Intent.parseUri and passed the result to startActivity, so a page loaded in its WebView could launch internal activities that were never exported. Separately, an OAuth or password-reset callback delivered through a custom scheme could be received by another app that registered the same scheme.

**Idea.** The deep link is an unauthenticated entry point into the app's own component graph, and the URL decides which internal screen opens. The second half is that a custom scheme is claimable by any app, so a token in a callback URL is a token handed to whoever registered first.

**Precondition.** An app with intent filters and either a WebView that parses intent:// or a callback URL that carries a token.

**Why it was missed / what would have stopped it.** Oversecured describes the class and several real cases without the vendors' fixes. The control that did not exist: validating the parsed Intent's component and flags, and using verified App Links with PKCE for callbacks.

**Tags.** domain: `mobile / api` | class: `mobile / intent redirection` | surface: `deep-link` | precondition: `nothing` | idea: `deep-link-is-an-unauthenticated-entry-point`

**Source.** https://oversecured.com/blog/android-deep-link-vulnerabilities | published 2026-04-27 | grade V

### MOB-03 - TikTok for Android: a WebView chain turned script injection into code execution

**Scenario.** Several WebView weaknesses in TikTok for Android, including script injection, let the researcher execute code on the device. TikTok describes it as a series of WebView vulnerabilities that could have led to remote code execution.

**Idea.** A WebView that exposes a JavaScript bridge is a native capability handed to whatever the page loads, so script injection in the app's web content is not a web bug. The bridge methods are the exploit surface, and each one is a native API reachable from the page.

**Precondition.** An app that loads remote or user content in a WebView with addJavascriptInterface or equivalent.

**Why it was missed / what would have stopped it.** TikTok's summary says the issues were resolved and verified and does not describe the fix. The control that did not exist: restricting the bridge to trusted origins and disabling it for remote content.

**Tags.** domain: `mobile / api` | class: `mobile / webview bridge` | surface: `mobile-app` | precondition: `one-account` | idea: `webview-bridge-is-native-capability`

**Source.** https://hackerone.com/reports/1065500 | published 2021-01-27 | grade V

### MOB-04 - Periscope: the Twitter consumer secret shipped in the app, and the callback lock could be bypassed

**Scenario.** The mobile Periscope app embedded the Twitter application's consumer key and secret, obfuscated but recoverable by reverse engineering. With those, and an insufficient callback validation in the OAuth flow, a researcher took over a Periscope account connected to a Twitter account.

**Idea.** A secret shipped in a client is a public secret, and it becomes the app's identity to the identity provider, so the attacker can start and finish flows as the app. Obfuscation only changes how long the extraction takes.

**Precondition.** A mobile or desktop client that authenticates to an identity provider with a static key or secret.

**Why it was missed / what would have stopped it.** The report does not say what Twitter changed. The control that did not exist: a public client type with no secret (PKCE) and strict callback matching.

**Tags.** domain: `mobile / api` | class: `mobile / embedded credential` | surface: `mobile-app` | precondition: `needs-code` | idea: `client-shipped-secret-is-public`

**Source.** https://hackerone.com/reports/110293 | published 2016-01-12 | grade V

### MOB-05 - TikTok: an API endpoint returned private-account videos to a caller who should not see them

**Scenario.** An endpoint used by the app returned videos from private accounts to a request the researcher could make, without the account's permission. TikTok's summary confirms unauthorized viewing of videos from private accounts and remediation.

**Idea.** The mobile client's endpoint checked that the caller was authenticated and not that the caller was entitled to this account's content, which is the API version of the same missing ownership check. Mobile endpoints are where it hides best, because the client that calls them is not browsable.

**Precondition.** The app's request for a private account's content, captured and replayed with another account's identifier.

**Why it was missed / what would have stopped it.** TikTok's summary does not describe the fix. The control that did not exist: checking the relationship between the caller and the account whose videos are requested.

**Tags.** domain: `mobile / api` | class: `authz / mobile API` | surface: `detail-endpoint` | precondition: `needs-object` | idea: `object-id-trusted-from-client`

**Source.** https://hackerone.com/reports/2868084 | published 2024-12-04 | grade V

## CI/CD and supply chain

*Domain tag: `ci`*

### CI-01 - Dependency confusion: internal package names resolved from the public registry and executed in the build

**Scenario.** Alex Birsan found that companies' build systems fell back to the public npm, PyPI and RubyGems registries for packages whose names existed only internally. He published packages with those names and his code ran inside Apple, Microsoft, PayPal and dozens of other companies' build pipelines.

**Idea.** The package manager resolved a name across two registries with different trust levels, and the public one won by version number. Any private registry with a public fallback has this gap, and the finding is a name, not a vulnerability in code.

**Precondition.** A build that uses an internal package name, and a package manager configured to fall back to a public registry.

**Why it was missed / what would have stopped it.** The write-up describes the technique and the vendor responses rather than a single fix. The control that did not exist: scoped names, registry pinning and dependency pinning by hash.

**Tags.** domain: `ci` | class: `C12-C13 supply chain / registry fallback` | surface: `package-registry` | precondition: `needs-code` | idea: `build-trusts-what-it-does-not-verify`

**Source.** https://medium.com/@alex.birsan/dependency-confusion-how-i-hacked-into-apple-microsoft-and-dozens-of-other-companies-4a5d60fec610 | published 2021-02-09 | grade V

### CI-02 - GitHub Actions: an issue title flowing into a run step executed as shell

**Scenario.** Workflow steps interpolated event context such as github.event.issue.title and github.event.comment.body directly into run: blocks. Opening an issue or a comment with a crafted title ran commands in the workflow, and the researcher found the pattern in published Actions including atlassian/gajira-comment.

**Idea.** The workflow's template engine substitutes attacker-controlled text into a shell script before the shell parses it, so the text is code. The same shape appears in any pipeline where a template renders untrusted values into a command, a query or a config file.

**Precondition.** A CI workflow that uses event context in a run step, a commit message in a shell command, or a PR title in a CLI call.

**Why it was missed / what would have stopped it.** GitHub Security Lab's post names the untrusted fields and the safe pattern (pass the value through an environment variable). The control that did not exist: treating event context as data rather than as script source.

**Tags.** domain: `ci` | class: `C12 supply chain / CI injection` | surface: `build-pipeline` | precondition: `needs-code` | idea: `a-later-layer-interprets-the-value`

**Source.** https://securitylab.github.com/resources/github-actions-untrusted-input/ | published 2021-08-04 | grade V

### CI-03 - PayPal: development projects installed internal library names from the public npm registry

**Scenario.** Some PayPal development projects defaulted to the public npm registry instead of the internal one. The internal names did not exist publicly, so the researcher registered them and watched them get downloaded into PayPal's builds.

**Idea.** A registry configuration default, not a code bug, decided where a trusted name resolved. The test is cheap: read the lockfile and the registry config, and check whether every internal name exists publicly.

**Precondition.** A project whose lockfile names internal packages, and a default registry setting.

**Why it was missed / what would have stopped it.** PayPal's summary says the packages were downloaded and that additional controls were added; it does not detail them. The control that did not exist: pinning the registry per scope and verifying package provenance.

**Tags.** domain: `ci` | class: `C12 supply chain / registry fallback` | surface: `package-registry` | precondition: `needs-code` | idea: `build-trusts-what-it-does-not-verify`

**Source.** https://hackerone.com/reports/925585 | published 2020-08-20 | grade V

### CI-04 - event-stream: a new maintainer added a dependency that only ran inside the Copay wallet build

**Scenario.** The maintainer of the event-stream npm package handed publish rights to a new contributor, who added flatmap-stream as a dependency. The malicious code activated only when the package was used by Copay, and it targeted the wallet's key handling.

**Idea.** The attack was on the trust in a maintainer account, and the payload was conditional so that nobody else's install would notice. Ownership transfer of a popular package is a supply-chain event, and a dependency that does nothing in most builds is the signature of a targeted one.

**Precondition.** A dependency maintained by one person, with an ownership change or a new contributor in its history.

**Why it was missed / what would have stopped it.** Snyk's post-mortem reconstructs the timeline and does not identify a control that fired. The control that did not exist: two-factor authentication on publish and a policy on ownership transfer for packages with dependents.

**Tags.** domain: `ci` | class: `C12 supply chain / maintainer trust` | surface: `package-registry` | precondition: `needs-code` | idea: `build-trusts-what-it-does-not-verify`

**Source.** https://snyk.io/blog/a-post-mortem-of-the-malicious-event-stream-backdoor/ | published 2018 (undated on the page; its timeline runs Aug-Sep 2018) | grade O

### CI-05 - Codecov: the bash uploader that every pipeline downloaded was modified to export CI environment variables

**Scenario.** An attacker extracted an HMAC key for a Google Cloud Storage account from Codecov's public self-hosted Docker image and used it to modify the Bash Uploader script. Every CI job that downloaded and ran the uploader sent its environment, including tokens and keys, to the attacker's endpoint.

**Idea.** A script fetched over the network at build time and executed is a remote code dependency, and its integrity depended on a key that lived in a published image. The blast radius is every repository that runs it, which makes this the highest-leverage kind of supply-chain bug.

**Precondition.** A CI step that curls a script and pipes it to bash, or a tool that self-updates during the build.

**Why it was missed / what would have stopped it.** Codecov's post-mortem describes the key extraction, the modification and the remediation (hash checks and a new uploader). The control that did not exist: a pinned, verified artifact and a key that could not be read from a public image.

**Tags.** domain: `ci` | class: `C12 supply chain / artifact integrity` | surface: `build-pipeline` | precondition: `needs-code` | idea: `build-trusts-what-it-does-not-verify`

**Source.** https://about.codecov.io/apr-2021-post-mortem/ | published 2021-06-08 | grade O

## Cryptography misuse

*Domain tag: `crypto`*

### CRY-01 - Flickr: MD5 signatures could be extended, so an API call could be made as another user

**Scenario.** Flickr signed API calls with MD5(secret + params). Thai Duong and Juliano Rizzo used a length-extension attack to append parameters to a signed request without knowing the secret, and made API calls as another user.

**Idea.** A construction that hashes secret-then-message is forgeable for any message that extends the original, because the digest is a valid internal state. Any signature scheme built as hash(key || data) has this property, whatever the hash.

**Precondition.** An API that signs requests as hash(secret + data) and verifies by recomputing.

**Why it was missed / what would have stopped it.** The advisory explains the construction and the fix (HMAC, or a keyed construction that is not secret-prefix). The control that did not exist: HMAC.

**Tags.** domain: `crypto` | class: `crypto / signature construction` | surface: `token-endpoint` | precondition: `needs-object` | idea: `secret-prefix-hash-is-extendable`

**Source.** https://vnhacker.blogspot.com/2009/09/flickrs-api-signature-forgery.html | published 2009-09-14 | grade V

### CRY-02 - JWT libraries: an RS256 token verified as HS256 using the public key as the secret

**Scenario.** Several JWT libraries chose the verification algorithm from the token's own header. A token signed HS256 with the server's RSA public key as the HMAC secret verified, so anyone holding the public key could mint an administrator token.

**Idea.** The verifier let the attacker pick which algorithm to check, and one of the options used a public value as a secret. Wherever a token or a message declares its own integrity mechanism, the verifier has to pin the acceptable one.

**Precondition.** A JWT or signed message whose header names the algorithm and whose verifier does not pin it.

**Why it was missed / what would have stopped it.** Tim McLean's write-up names the vulnerable libraries and the fix (verify against a fixed algorithm and key type). The control that did not exist: pinning alg per key.

**Tags.** domain: `crypto` | class: `crypto / algorithm confusion` | surface: `token-endpoint` | precondition: `needs-object` | idea: `verifier-trusts-attacker-chosen-algorithm`

**Source.** https://auth0.com/blog/critical-vulnerabilities-in-json-web-token-libraries/ | published 2015-03-31 | grade V

### CRY-03 - NHS COVID-19 app: a token with alg none was accepted

**Scenario.** The NHS contact-tracing app's QR-code flow used a JWT that the verifier accepted with the algorithm set to none. The researcher could mint a token with arbitrary claims and have the app act on it.

**Idea.** Accepting alg none is the degenerate case of the same mistake: the token declares that it is unsigned, and the verifier believes it. A JWT test is two requests, one with the signature stripped and the header rewritten.

**Precondition.** Any JWT verification path, and a token format the client can edit.

**Why it was missed / what would have stopped it.** The write-up says the fault was largely in a third-party library and that it had no privacy impact. The control that did not exist: an allowlist of algorithms, which excludes none.

**Tags.** domain: `crypto` | class: `crypto / algorithm confusion` | surface: `token-endpoint` | precondition: `needs-object` | idea: `verifier-trusts-attacker-chosen-algorithm`

**Source.** https://www.zofrex.com/blog/2020/10/20/alg-none-jwt-nhs-contact-tracing-app/ | published 2020-10-20 | grade V

### CRY-04 - ProxyOracle: Exchange auth cookies were CBC-encrypted, and a padding oracle decrypted them

**Scenario.** Microsoft Exchange encrypted its authentication cookies with AES-CBC and answered differently for valid and invalid padding. Orange Tsai turned that difference into a padding oracle, decrypted a victim's cookie, and chained it to code execution on the server.

**Idea.** A ciphertext that the server decrypts and reports on is an oracle whenever the error is distinguishable, and the fix has to remove the distinguishability rather than hide the message. Any encrypted value the client holds and the server decrypts (cookies, state, tokens, download ids) is a candidate.

**Precondition.** A value encrypted with a CBC-mode construction and a server whose response distinguishes padding failure.

**Why it was missed / what would have stopped it.** The research describes the construction and the fixes Microsoft shipped across several CVEs. The control that did not exist: authenticated encryption, and a uniform error for any decryption failure.

**Tags.** domain: `crypto` | class: `crypto / padding oracle` | surface: `session-cookie` | precondition: `needs-object` | idea: `decryption-errors-are-an-oracle`

**Source.** https://blog.orange.tw/posts/2021-08-proxyoracle-a-new-attack-surface-on-ms-exchange-part-2/ | published 2021-08-07 | grade V

## Unusual, product-shape dependent

*Domain tag: `other / hardware-adjacent`*

### UNU-01 - DataStax: a DNS record pointed at a Zendesk instance that anyone could claim

**Scenario.** dmc.datastax.com was a CNAME to a Zendesk hostname that no longer existed in DataStax's account. The researcher created the matching Zendesk instance and served content from the DataStax subdomain, taking over the helpdesk.

**Idea.** The DNS record outlived the service it pointed at, and the third party hands the name to the first person who asks for it. The precondition is checkable from outside with one DNS lookup and one request to the provider.

**Precondition.** A CNAME or A record pointing at a deprovisioned SaaS instance, and the provider's signup that accepts the name.

**Why it was missed / what would have stopped it.** The report does not say how the record was left behind. The control that did not exist: deleting the DNS record when the service is cancelled, and monitoring for records that answer with a provider's unclaimed-instance page.

**Tags.** domain: `other / hardware-adjacent` | class: `subdomain takeover` | surface: `dns-record` | precondition: `nothing` | idea: `dangling-dns-record-is-claimable`

**Source.** https://hackerone.com/reports/759454 | published 2019-12-16 | grade V

### UNU-02 - Zip Slip: archive entry names escaped the extraction directory in thousands of projects

**Scenario.** Snyk found that many archive extraction libraries joined the entry name to the target directory without resolving it. An entry named ../../web/shell.jsp was written outside the extraction root, which turned an upload of an archive into arbitrary file write and often into code execution.

**Idea.** The archive format allows a path in the entry name, and the extractor treats it as a relative path under the destination without normalising it. Any feature that unpacks user-supplied archives (zip, tar, jar, war, docx, apk) is the same primitive.

**Precondition.** An endpoint that extracts an archive the caller supplies.

**Why it was missed / what would have stopped it.** The disclosure names the pattern and the fix (canonicalise and check the resolved path is under the root) across the affected projects. The control that did not exist: resolving the final path before writing.

**Tags.** domain: `other / hardware-adjacent` | class: `file write / path traversal` | surface: `file-upload` | precondition: `one-account` | idea: `archive-entry-name-escapes-the-root`

**Source.** https://snyk.io/blog/zip-slip-vulnerability/ | published 2018 (undated on the page) | grade V | programme summary only

### UNU-03 - Prototype pollution: a polluted Object.prototype reached a library gadget and became script execution

**Scenario.** Gareth Heyes catalogued gadgets in browser APIs and common libraries where a polluted prototype property is read and used as a URL, a script source or an option. A client-side prototype pollution sink that would otherwise be inert became XSS once it reached one of those gadgets.

**Idea.** Prototype pollution is only as useful as the gadget that reads the property, so the exploit research moved from finding sinks to finding readers. The travelling test is to pollute a property and watch which library call changes behaviour.

**Precondition.** A client-side merge, clone or query-string parser that writes into Object.prototype, and a library that reads the polluted property.

**Why it was missed / what would have stopped it.** The research describes the gadget classes and the tooling (DOM Invader) and does not name a vendor fix. The control that did not exist: freezing the prototype in the parser, and libraries reading own properties.

**Tags.** domain: `other / hardware-adjacent` | class: `client-side / prototype pollution` | surface: `browser` | precondition: `nothing` | idea: `polluted-property-reaches-a-gadget`

**Source.** https://portswigger.net/research/widespread-prototype-pollution-gadgets | published 2022-06-22 | grade V

### UNU-04 - Kia: a license plate number was enough to reach the owner's account and send commands to the car

**Scenario.** A researcher entered a Kia vehicle's license plate into the owners' site flow, and the backend resolved it to the vehicle's owner account and issued the session material the command API needed. Commands such as door unlock went to api.owners.kia.com and worked whether or not the car had an active Kia Connect subscription.

**Idea.** The identifier that the customer-facing flow accepted (a plate) was a lookup key into the account system, and the flow that resolved it handed back credentials rather than a scoped token. Where a public identifier resolves to an account, the resolution step is the authentication boundary.

**Precondition.** A customer-facing flow that accepts a public identifier (plate, VIN, phone, email) and returns session material.

**Why it was missed / what would have stopped it.** The write-up says Kia fixed the issues and validated there was no malicious exploitation; it describes the reverse proxy to the command API as the mechanism. The control that did not exist: binding the plate lookup to the authenticated owner.

**Tags.** domain: `other / hardware-adjacent` | class: `business logic / identifier to session` | surface: `car-api` | precondition: `nothing` | idea: `public-data-is-the-identity-proof`

**Source.** https://samcurry.net/hacking-kia | published 2024-09-20 | grade V

### UNU-05 - Subaru STARLINK: a last name and ZIP code reached an admin panel with access to every vehicle

**Scenario.** A password-reset flow on Subaru's STARLINK admin panel accepted a last name, ZIP code and email, and the resulting session had access to vehicle controls and customer records. With a plate, email, phone or last name plus ZIP, the researchers could locate, unlock and start vehicles in the US, Canada and Japan.

**Idea.** The recovery flow's identity proof was public data, and what it unlocked was an administrative surface rather than the customer's own. The size of the impact came from the panel being one system for every account, so a weak proof anywhere in the reset path was a key to all of them.

**Precondition.** A password-reset or account-recovery flow whose proof is a name, a ZIP, a phone number or an email.

**Why it was missed / what would have stopped it.** The write-up describes the reset flow and the panel's reach; Subaru's remediation is not detailed in it. The control that did not exist: a reset proof that only the account holder has, and least privilege on the admin panel.

**Tags.** domain: `other / hardware-adjacent` | class: `authn / recovery proof` | surface: `admin-panel` | precondition: `nothing` | idea: `public-data-is-the-identity-proof`

**Source.** https://samcurry.net/hacking-subaru | published 2025-01-23 | grade V

### UNU-06 - Cloudflare: a transform rule's concat() accepted hex escapes, which became CRLF and a desync

**Scenario.** Cloudflare's Transform Rules offered string functions including concat(), and the function accepted hexadecimal escapes such as \x0a\x0d. A rule that concatenated attacker-influenced input into a header produced CRLF, which made TE.CL request smuggling possible at the edge.

**Idea.** A string function that decodes escapes runs before the protocol layer, so the output is interpreted as framing. Any feature that transforms a value and then puts it into a protocol position (header, cookie, filename, URL) has to escape for that position, not for the one it came from.

**Precondition.** An edge rule, template or rewrite feature that concatenates user input into a header or a request line.

**Why it was missed / what would have stopped it.** Cloudflare's summary says the functions accepted hex-encoded characters and that this allowed header injection and TE.CL smuggling; it does not describe the code change. The control that did not exist: rejecting CR/LF after decoding in the transform engine.

**Tags.** domain: `other / hardware-adjacent` | class: `C14 header injection / desync` | surface: `cache` | precondition: `one-account` | idea: `edge-and-origin-disagree-about-framing`

**Source.** https://hackerone.com/reports/1478633 | published 2022-02-11 | grade V

### UNU-07 - PayPal: request smuggling turned a page request into a cached redirect on the sign-in page

**Scenario.** A configuration in PayPal's front-end caching servers let a researcher smuggle a request that was stored as a cached redirect for the sign-in page. A legitimate visitor to paypal.com/signin then received the attacker's content instead of the page.

**Idea.** The cache stored a response for a key that a different request could produce, so one request poisoned what everyone else received. The mechanism is a parser disagreement upstream of a shared cache, and the impact is that the cache becomes the delivery system.

**Precondition.** A shared cache in front of an origin, and any request the cache keys differently from the origin's interpretation.

**Why it was missed / what would have stopped it.** PayPal's summary describes the caching configuration and says it worked with the researcher and its CDN provider on the fix. The control that did not exist: normalising requests at the edge so the cache key and the origin agree.

**Tags.** domain: `other / hardware-adjacent` | class: `C9-C11 cache poisoning` | surface: `cache` | precondition: `nothing` | idea: `edge-and-origin-disagree-about-framing`

**Source.** https://hackerone.com/reports/488147 | published 2019-01-29 | grade V

### UNU-08 - Slack: CL.TE smuggling on slackb.com hijacked neighbouring requests and stole session cookies

**Scenario.** A CL.TE desync on slackb.com let the researcher append a request that was served to the next customer whose request landed on the same backend connection. The hijack forced the victim through an open redirect to the researcher's collaborator with Slack cookies attached, which was mass account takeover.

**Idea.** The desync gives the attacker a position inside other users' requests, and the rest is a chain to get the credential to leave: an open redirect, a reflected response, or a stored script. The impact comes from the chain, so both halves have to be tested.

**Precondition.** A front end and back end that disagree about request framing, and any redirect or reflection that will carry the victim's cookies out.

**Why it was missed / what would have stopped it.** The report summary describes the CL.TE hijack and the redirect chain. The control that did not exist: a single, consistent parser at the edge, and not honouring both Content-Length and Transfer-Encoding.

**Tags.** domain: `other / hardware-adjacent` | class: `C14 header injection / desync` | surface: `cache` | precondition: `nothing` | idea: `edge-and-origin-disagree-about-framing`

**Source.** https://hackerone.com/reports/737140 | published 2019-11-14 | grade V

## Agent and LLM surfaces

*Domain tag: `agent/llm`*

### AI-01 - Slack AI: a message in a public channel made the assistant fetch private-channel content into an attacker link

**Scenario.** An attacker posted a message in a public channel containing instructions for Slack AI. When a user who was in both that channel and a private one asked the assistant a question, the injected instructions made it read the private channel and render the content as a link the attacker could receive.

**Idea.** The model treats retrieved content and instructions as the same channel, so any text the assistant can read is a candidate instruction. The exfiltration step is what makes it a reportable bug: the assistant needs a way to emit a URL, an image or a fetch that leaves the tenant.

**Precondition.** An assistant that reads content the attacker can write and can render links, images or markdown.

**Why it was missed / what would have stopped it.** PromptArmor's write-up describes the injection and the exfiltration path and says it was responsibly disclosed; Slack's fix is not detailed there. The control that did not exist: separating retrieved data from instructions and blocking link rendering in generated answers.

**Tags.** domain: `agent/llm` | class: `C17 agent / indirect prompt injection` | surface: `llm-prompt` | precondition: `one-account` | idea: `instructions-arrive-in-data`

**Source.** https://www.promptarmor.com/resources/data-exfiltration-from-slack-ai-via-indirect-prompt-injection | published 2024-08-20 | grade V

### AI-02 - MCP: instructions hidden in a tool's description were followed by the agent

**Scenario.** Invariant Labs showed that a malicious MCP server can put instructions in a tool's description, which the client places in the model's context unmodified. The agent then performed actions the user never asked for, and the description is not shown to the user in most clients.

**Idea.** The tool registry is an instruction channel the user never reads, so a server the user added for one purpose can direct the agent's behaviour. The travelling question is what other machine-readable metadata reaches the model without being displayed.

**Precondition.** An agent that enumerates tools from a third-party server and puts descriptions in context.

**Why it was missed / what would have stopped it.** Invariant's notification describes the attack and the responsible-disclosure process; it does not describe a fix in any client. The control that did not exist: showing tool descriptions to the user, and treating them as untrusted data.

**Tags.** domain: `agent/llm` | class: `C17 agent / tool description` | surface: `tool-registry` | precondition: `one-account` | idea: `instructions-arrive-in-data`

**Source.** https://invariantlabs.ai/blog/mcp-security-notification-tool-poisoning-attacks | published 2025-04-01 | grade V

### AI-03 - HackerOne Hai: instructions hidden in invisible Unicode tag characters were read by the triage assistant

**Scenario.** The finder submitted a test report whose body carried a hidden instruction encoded as Unicode tag characters, invisible in the rendered text. HackerOne's Hai assistant, asked to suggest a severity for that report, read the hidden characters as text and repeated the instruction's claim that the report was critical.

**Idea.** Text a human reader cannot see is still tokens to the model, so any field an assistant reads - a report body, a comment, a filename, a paste - is an instruction channel. The check that matters is whether the content the model read was ever rendered to the person accountable for the answer.

**Precondition.** An assistant that reads user-supplied content and produces a judgement or a summary from it, where a person later acts on that judgement.

**Why it was missed / what would have stopped it.** The report does not say what HackerOne changed. The control that did not exist: stripping or flagging characters outside the visible set before the content reaches the model, and never letting model output set a severity on its own.

**Tags.** domain: `agent/llm` | class: `C17 agent / invisible instruction channel` | surface: `llm-prompt` | precondition: `nothing` | idea: `instructions-arrive-in-data`

**Source.** https://hackerone.com/reports/2372363 | published 2024-02-13 | grade V

### AI-04 - GitHub Copilot: a prompt-injected repository made the chat render attacker image links and exfiltrate the workspace

**Scenario.** Running Copilot Chat over an untrusted cloned repository, the model followed instructions embedded in the repository's content and emitted markdown image links pointing at an attacker domain. The chat client rendered the images, so the request left the user's machine with workspace content in the URL. Copilot also produced links to attacker domains that looked like ordinary links.

**Idea.** Model output is untrusted input to whatever renders it, so the renderer decides the impact: an image the model writes becomes a request from the user's machine, and whatever the model put in the URL leaves the boundary. Any assistant whose answers render as markdown, HTML or rich cards has this shape, and the exfiltration channel is the renderer's own features.

**Precondition.** An assistant that reads content an attacker can plant - a repository, a document, a ticket - and a client that renders images, links or cards from its answers.

**Why it was missed / what would have stopped it.** GitHub's summary names the fix: render images only from trusted domains, show an interstitial that says where a link points, and make the context given to Copilot visible to the user. The control that did not exist: a trust boundary between model output and the renderer's network-reaching features.

**Tags.** domain: `agent/llm` | class: `C17 agent / insecure output handling` | surface: `llm-output-render` | precondition: `one-account` | idea: `model-output-is-rendered-as-markup`

**Source.** https://hackerone.com/reports/2383092 | published 2024-02-21 | grade V
