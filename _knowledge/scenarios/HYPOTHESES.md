# HYPOTHESES - combinations no scenario covers

**Every entry on this page is a hypothesis with no evidence behind it.** Nothing here was collected from a
published report, and nothing here is a scenario. There are two kinds, and the heading says which:

- a **combination of two idea keys** that appear in the corpus separately and never together, marked
  `(no evidence)`;
- a **combination our own findings suggest** and nobody has tested, marked `(no evidence, from our own
  findings)`, with the finding it comes from named in the entry.

A hypothesis is falsifiable when a single request could show it is false. Each one below says what you would
need on a target, what a positive looks like, and the cheapest single request that would kill it.

## HYPOTHESIS (no evidence) - `object-id-trusted-from-client` x `check-then-act-race`

*Both keys are in the corpus: `object-id-trusted-from-client` has 7 entries, `check-then-act-race` has 2. No entry combines them.*

**Claim.** An object-level ownership check and a write that happen in two steps can be raced: the object is moved into the caller's tenant between the check and the write, or the ownership field is rewritten after the check passes.

**What you would need on a target.** Two accounts, an update endpoint that takes an owner or tenant field, and a second endpoint that can change that field.

**What a positive looks like.** The object's owner changes under a concurrent request, and the caller can read or write it afterwards; or a create-with-owner request lands an object in a tenant the caller does not belong to.

**Cheapest kill.** One update request that sets the owner or tenant field to an id you do not belong to, then one read as the other tenant. If the write is refused at the check, there is no window for the race to open.

## HYPOTHESIS (no evidence) - `verification-completes-without-the-secret` x `check-then-act-race`

*Both keys are in the corpus: `verification-completes-without-the-secret` has 3 entries, `check-then-act-race` has 2. No entry combines them.*

**Claim.** A verification step that can be satisfied without the secret is also racy: two parallel verifies against a single-use code can both succeed, so the second one proves nothing about who holds the code.

**What you would need on a target.** A verify endpoint for a single-use code, and the ability to send it twice at once.

**What a positive looks like.** Two concurrent verifies both return success, or the second returns success after the first has consumed the code.

**Cheapest kill.** Send the same single-use code to the verify endpoint twice in a row from the same session. If the second returns already-used, the window is closed by the read and the race has nothing to win.

## HYPOTHESIS (no evidence) - `preview-feature-is-an-http-client` x `unexpected-response-mode-puts-tokens-somewhere-unguarded`

*Both keys are in the corpus: `preview-feature-is-an-http-client` has 0 entries, `unexpected-response-mode-puts-tokens-somewhere-unguarded` has 0. No entry combines them.*

**Claim.** A preview or unfurl feature will fetch an OAuth callback URL, and the fetch is enough to consume the code or to reveal whether the code was valid.

**What you would need on a target.** A link preview feature and any OAuth flow whose redirect_uri can be pointed at an attacker-controlled or attacker-observable URL.

**What a positive looks like.** The preview request consumes the authorization code (the victim's client then fails), or the preview response contains the code or token in a fragment or body.

**Cheapest kill.** Point the preview or unfurl at a URL you control that logs the hit. If the fetch arrives, the feature is an HTTP client; if it does not, no response-mode question exists.

## HYPOTHESIS (no evidence) - `template-substitution-into-a-command` x `third-party-parser-decides-what-the-file-is`

*Both keys are in the corpus: `template-substitution-into-a-command` has 0 entries, `third-party-parser-decides-what-the-file-is` has 2. No entry combines them.*

**Claim.** A build or import pipeline that runs a converter (ImageMagick, ffmpeg, LibreOffice, pandoc) on an artifact whose name or metadata comes from a commit, a PR title or an uploaded file executes whatever the converter is told to execute.

**What you would need on a target.** A pipeline that converts uploaded or committed files, and a value from the same source that reaches a command line.

**What a positive looks like.** A filename or commit message with a flag or a shell metacharacter changes the converter's behaviour, or the converter writes outside its output directory.

**Cheapest kill.** Commit one file whose name starts with a dash and one whose name contains a semicolon to a pipeline that converts it. If the build log shows the name passed as a single argument, the converter is not injectable.

## HYPOTHESIS (no evidence) - `dangling-dns-record-is-claimable` x `unverified-claim-trusted-by-relying-parties`

*Both keys are in the corpus: `dangling-dns-record-is-claimable` has 1 entries, `unverified-claim-trusted-by-relying-parties` has 2. No entry combines them.*

**Claim.** A takeover of a subdomain that hosts a SAML metadata URL, an OIDC discovery document or a JS bundle gives the attacker the identity provider's own documents, not just a page.

**What you would need on a target.** A DNS record pointing at a deprovisioned SaaS instance, and a relying party that fetches metadata or configuration from that hostname.

**What a positive looks like.** The claimed instance serves a discovery document or metadata that the relying party accepts, and a login completes against the attacker's keys.

**Cheapest kill.** One `dig CNAME` on the subdomain. If it does not point at a deprovisioned provider, there is no takeover to escalate.

## HYPOTHESIS (no evidence) - `secret-prefix-hash-is-extendable` x `opaque-encoded-value-carries-a-scheme`

*Both keys are in the corpus: `secret-prefix-hash-is-extendable` has 1 entries, `opaque-encoded-value-carries-a-scheme` has 0. No entry combines them.*

**Claim.** A signed value that is also base64-encoded is extended in the decoded form; the extension adds a parameter or changes a scheme, and the signature still verifies because the construction is hash(secret||data).

**What you would need on a target.** A signed, encoded parameter (download link, export URL, webhook payload) whose verifier recomputes the digest over the raw string.

**What a positive looks like.** The modified value is accepted and the server acts on the appended parameter.

**Cheapest kill.** Take one signed URL, decode it, append a parameter, re-encode it and send it once. A 200 proves the construction is hash(secret||data) and the extension is real.

## HYPOTHESIS (no evidence) - `polluted-property-reaches-a-gadget` x `webview-bridge-is-native-capability`

*Both keys are in the corpus: `polluted-property-reaches-a-gadget` has 1 entries, `webview-bridge-is-native-capability` has 1. No entry combines them.*

**Claim.** Prototype pollution inside a mobile WebView can reach a JavaScript bridge method, turning a client-side parser bug into a native capability call.

**What you would need on a target.** An app with a JS bridge and a client-side merge or query parser that writes into the prototype.

**What a positive looks like.** A polluted property causes the bridge to be called with attacker-chosen arguments, or the bridge method is reachable from a page the attacker can influence.

**Cheapest kill.** Load the app's WebView with a page that sets one property on `Object.prototype`, then check whether the bridge object resolves and is callable. One page load answers it.

## HYPOTHESIS (no evidence) - `instructions-and-data-share-one-channel` x `stored-url-fetched-on-a-schedule`

*Both keys are in the corpus: `instructions-and-data-share-one-channel` has 0 entries, `stored-url-fetched-on-a-schedule` has 0. No entry combines them.*

**Claim.** An agent that can write a webhook or an integration URL will store an internal address, and the platform fetches it later from its own network, so prompt injection becomes SSRF.

**What you would need on a target.** An agent with a tool that creates or updates a webhook, and a platform that delivers to it.

**What a positive looks like.** The webhook delivery reaches an internal host or the metadata service, visible in the delivery log or in the response body the platform stores.

**Cheapest kill.** Create one webhook pointing at `127.0.0.1` on a port you know is closed, then read the delivery log. A connection-refused recorded from the platform's own network is the whole finding.

## HYPOTHESIS (no evidence) - `deep-link-is-an-unauthenticated-entry-point` x `host-header-becomes-destination`

*Both keys are in the corpus: `deep-link-is-an-unauthenticated-entry-point` has 1 entries, `host-header-becomes-destination` has 1. No entry combines them.*

**Claim.** A deep link that carries a base URL or a host parameter will be used to build the app's next API call, so the link chooses where the app sends its token.

**What you would need on a target.** A deep link that accepts a host, an origin or a full URL, and an app that builds API calls from it.

**What a positive looks like.** A crafted link makes the app send its bearer token to a host the attacker controls.

**Cheapest kill.** Send one deep link carrying your own host and watch that host for a request from the app. A token in the request is the positive; nothing arriving closes it.

## HYPOTHESIS (no evidence) - `build-trusts-what-it-does-not-verify` x `permission-model-does-not-cover-the-surface`

*Both keys are in the corpus: `build-trusts-what-it-does-not-verify` has 5 entries, `permission-model-does-not-cover-the-surface` has 3. No entry combines them.*

**Claim.** The pipeline paths added after a build policy was written (a new runner, a new artifact store, a new OIDC integration) sit outside the checks that cover the old ones, so the policy is enforced everywhere except where the newest code runs.

**What you would need on a target.** A repository with two pipeline generations, or a second CI system used by one team.

**What a positive looks like.** A workflow on the newer path completes a step that the policy blocks on the older one, with no approval recorded.

**Cheapest kill.** Dispatch the same benign step on the newer pipeline path once. If the policy blocks it with the same message as the older path, the policy covers both.

## HYPOTHESIS (no evidence) - `quantity-or-amount-trusted` x `filter-language-is-a-query-language`

*Both keys are in the corpus: `quantity-or-amount-trusted` has 1 entries, `filter-language-is-a-query-language` has 1. No entry combines them.*

**Claim.** A filter or expression parameter that is also used to compute a total lets the client write the arithmetic, so the negative-quantity trick becomes an arbitrary expression.

**What you would need on a target.** An endpoint that accepts a filter or expression and returns a computed amount.

**What a positive looks like.** An expression in the filter changes a returned total or a stored balance.

**Cheapest kill.** Send one filter or expression parameter containing a negative or a computed value and read the returned total. An unchanged total closes it.

## HYPOTHESIS (no evidence) - `renderer-fetches-what-the-document-names` x `archive-entry-name-escapes-the-root`

*Both keys are in the corpus: `renderer-fetches-what-the-document-names` has 0 entries, `archive-entry-name-escapes-the-root` has 1. No entry combines them.*

**Claim.** An archive that is extracted and then rendered lets one file name another: the entry writes an HTML or template file into the renderer's search path, and the renderer then loads it as its own.

**What you would need on a target.** A feature that extracts an archive and renders a document from the same directory tree.

**What a positive looks like.** A file written by the archive is loaded by the renderer as a template, a config or a resource.

**Cheapest kill.** Upload one archive containing a file at the renderer's template path, then render the document once. If the renderer ignores it, the extraction and the renderer do not share a search path.

## HYPOTHESIS (no evidence, from our own findings) - `bearer-session-token-is-enough` x `object-id-trusted-from-client`

*From the estate, not from a report: the cart access code was measured dead on 2026-12-07 (no such field in the DTO, 400 on the field, 404 on the route, absent from the 351-path spec), and the same spec carries `/{baseSiteId}/wishlist/{wishlistCode}/share`. Nobody has tested the wishlist.*

**Claim.** The share operation mints a code or a link that is a bearer credential for the wishlist it names, so any holder reads the list without being a member, and the code is bound to the wishlist id rather than to a principal pair.

**What you would need on a target.** Two accounts, one wishlist, and a share operation that returns a code or a link.

**What a positive looks like.** The second principal, or a client with no session at all, reads the first principal's wishlist through the shared code.

**Cheapest kill.** One share from account A, then one GET of the returned link from account B's session and one from a clean profile. If the link needs A's session, the code is a pointer and not a credential, and the row closes.

## HYPOTHESIS (no evidence, from our own findings) - `permission-model-does-not-cover-the-surface` x `text-lands-in-an-html-context`

*From the estate: the client-side lane closed all twelve CMS and catalogue fields as not customer-writable, using the read endpoints and the documented OCC mutations. The write matrix covers the mutations, not every surface that writes the same component.*

**Claim.** The component data those templates bind is writable through a second surface the matrix does not cover - a form-definition or page-preview endpoint that accepts the same field names - so the negative holds only for the surfaces that were tested.

**What you would need on a target.** A customer account, the field names the templates bind, and any endpoint that accepts a field of the same name in a write.

**What a positive looks like.** A customer write to one of those field names returns 2xx, and a second session sees the new value rendered by the sanitizer pipe's `html` case.

**Cheapest kill.** One POST or PUT carrying a single field name from the template set, as a customer, to the form-definition or preview endpoint. A 403 or a field-not-found closes it; a 2xx opens it.

## HYPOTHESIS (no evidence, from our own findings) - `session-issued-before-the-flow-completes` x `bearer-session-token-is-enough`

*From the estate: F17 is gated on whether SD-EX-16 reaches a partner-hosted clinical session, and the programme's answer needs a login nobody can complete. This measurement settles the reach question without it.*

**Claim.** The signed `session_data` cookie and the 900s JWT stay valid against the partner-hosted clinical API after sign-out, so a credential captured before sign-out still reads clinical data on that host.

**What you would need on a target.** One account on the pharmacy app, the partner host's API path, and the cookie as it was set before sign-out.

**What a positive looks like.** A request to the partner host's `/api/v3` endpoint with the pre-sign-out cookie returns 200 and account data after the sign-out returned success.

**Cheapest kill.** Sign out, then replay one GET to the partner host with the cookie inside its 300s Max-Age. A 401 closes the reach question in one request; a 200 turns the gated row into a finding.

## HYPOTHESIS (no evidence, from our own findings) - `text-lands-in-an-html-context` x `permission-model-does-not-cover-the-surface`

*From the estate: the progress bar's `valueText` input is fed only by a translation-bundle string, which is why that row closed as a negative. The bundle is per-locale and nobody checked whether a customer can write into it.*

**Claim.** A customer-writable display preference - a name, a locale override, a saved instruction - lands in the string that feeds `valueText`, and the sanitizer pipe's `html` case renders it.

**What you would need on a target.** A customer account, a preference endpoint that accepts free text, and a page that renders the progress bar.

**What a positive looks like.** Markup written to the preference appears unescaped in the rendered progress bar in a second session.

**Cheapest kill.** One preference write containing a benign tag, then one page load. If the value comes back escaped, or the bundle turns out to be server-side only, it closes.

