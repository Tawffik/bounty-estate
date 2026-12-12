# OAuth artifact fixation - the authorization server lets the caller choose the code

Read this before the first request on a host that runs its own authorization server or an API gateway with an OAuth
policy. It holds the falsifier that closes a fixation on the code, the marker test that finds it in one request, and
what the published case actually paid (nothing), because the value here is the method and not the bounty.

**Ids here are local to this file** (`OCF-1` onwards). The class-axis row is `C73` in `../PRIMITIVES.md`; nothing in this
file was sent to a target of ours, and every quoted value is from the published writeup named under Provenance.

## 0. The shapes this file holds

| ID | Primitive | Class | Precondition it needs | Shape, where the source gives one | Provenance | Source | Tested against | Result |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| OCF-1 | The authorization server takes the code it will hand back from a request parameter when no import source is configured | authn / OAuth authorization server | A gateway or product running its own authorization server, and a valid authorization request to it | The request, one parameter added: [A: X135 "external_auth_code=attacker-chosen-code" captures/x135-apigee-oauth-artifact-fixation.md] and the answer that makes it a finding: [A: X135 "code=attacker-chosen-code&state=" captures/x135-apigee-oauth-artifact-fixation.md] | D | X135 O 2026-10-30, reported 2026-04-09, patched, bounty not awarded | - | - |
| OCF-2 | The source-selection element is absent, so the implementation reads a fixed form key instead of stopping | authn / OAuth authorization server | The product's decompiled or published policy code, where the fallback name can be read | The configured form, which is what the fallback stands in for: [A: X135 "<ExternalAuthorizationCode>external.idp.authorization_code</ExternalAuthorizationCode>" captures/x135-apigee-oauth-artifact-fixation.md], and the sibling keys that share the fallback: [A: X135 "external_access_token" captures/x135-apigee-oauth-artifact-fixation.md] | D | X135 O 2026-10-30 | - | - |

## 1. The falsifier: what closes an artifact fixation

An authorization server is supposed to choose its own authorization codes. It closes the class when the code it hands
back is one it generated, whatever the caller put in the request.

1. **A normal authorization request, with one extra form parameter.** The fixed fallback key the implementation uses for
   an imported artifact, carrying a value that cannot be mistaken for a generated code: `external_auth_code=ocf-marker`.
   The request is otherwise valid: a real client, a real redirect URI, a real scope.
2. **Read the `Location` header, not the body.** The oracle is the redirect's `code` parameter. If it equals the marker,
   the request chose the code. If it is a random value, the server generated one and the class is closed on that endpoint.
3. **The control is the same request without the parameter**, in the same minute. A random code in the control and the
   marker in the test is the finding. A marker in both means the parameter was never read, and a random value in both
   means the fallback does not exist on that build.

**What closes it:** a generated code in the test request. **What opens it:** the marker arriving back in `code`.
**What neither does:** a 200 with a login page, or an error naming the parameter, which says the request was read and
refused and is worth one line in the attempt file.

## 2. The requests that worked

The published case is Google Cloud Apigee's `OAuthV2` policy on runtime `1-17-0-apigee-6`, patched, reported
2026-04-09, published 2026-10-30.

- **The source is chosen in configuration, and the fallback is chosen when it is absent.** The policy element
  `ExternalAuthorizationCode` names the flow variable an imported code comes from. With no such element, the code path
  falls back to the literal `external_auth_code` and reads the caller's form under that name
  (`OAuthStepConstants.java:33`, `GenerateAuthorizationCodeExecution.java:41`,
  `AbstractOAuthStepExecution.buildRef:710,713`). `ExternalAuthorization` is a different setting: it decides whether the
  policy validates client credentials itself, not whether artifacts are imported.
- **The echo.** `external_auth_code=attacker-chosen-code` added to an otherwise valid authorization request came back as
  `Location: https://client.example/callback?code=attacker-chosen-code&state=...`, on a policy that imported nothing.
- **The echo is not the finding; the identity behind it is.** A victim account submitted the authorization request while
  signed in; the server stored the victim's authorization behind the chosen code; exchanging the known code produced an
  access token whose `end_user` was the victim. The control that separates "it echoed my string" from "it accepted my
  string as a credential" is an identity endpoint that resolves the token.
- **A confidential client with PKCE does not close it.** With a backend-for-frontend, the attacker begins the login and
  keeps the transaction cookie, state and PKCE verifier; the victim's browser submits the same public parameters plus the
  chosen code. The victim's own callback is rejected by the BFF, correctly, but the code stays stored. The attacker opens
  the callback in the browser that holds the cookie and the BFF supplies its own secret and the verifier that matches.
- **The same fallback covers the other two artifacts.** `external_access_token` in an implicit flow (token fixation),
  and `external_access_token` and `external_refresh_token` during an exchange (rebinding: an identifier that already
  exists changes owner). Token metadata can sit in a runtime node's cache for the documented 180 seconds, so a rebinding
  result is only trusted after a retry on another node or a wait.

## 3. What separated the paid report from the unpaid ones

The bounty was **not awarded**. The published case is a patched, acknowledged, zero-dollar report, so this file is a
method and not a precedent for money. The two things that made it reportable at all:

- **The chosen code carried the victim's identity**, shown by exchanging it and resolving the token, not by the echo.
- **Every ordinary control still worked.** The code was random when the server generated it, the client secret never
  left the server, PKCE verified the right verifier and state matched in the attacker's own transaction. The defect sat
  one step earlier: an absent setting silently chose a new source instead of stopping.

## 4. Reach on a stack we have already mapped (rule 71)

`[A: none]` - no stack row in this estate names an Apigee runtime or an OAuth gateway with artifact import. The nearest
surfaces the estate already holds are the authorization server on the hybris stack (`POST /authorizationserver/oauth/token`,
`S14`) and superdrug's OAuth2 client configuration (`S14`, `C59`); neither is shown to import an external artifact, and
neither is claimed here. A lane that finds a gateway in a target's stack looks for the marker test in section 1 before
anything else.

## 5. What this file does not hold

- **Not `state` compared against a cookie** (`C36`, Immich) and not a `redirect_uri` prefix or a missing `state`
  (`ATO-5`): both are authorization-request defects with a different oracle.
- **Not the MCP client login takeover** (`C4`): that is a client trusting the wrong metadata, not a server choosing a
  code.
- **No request line from a target of ours.** The shapes above are the published case's, and `Tested against` stays blank
  until a lane measures one.

## 6. The class-axis row for this family

- `C73` - authn / OAuth authorization server - the artifact source defaults to a caller-controlled form key

## Provenance

`_knowledge/EXTERNAL-ADOPTED.md` row 5, from the post that linked it; the writeup is
`https://bugs.exposed/posts/apigee-external-oauth-artifact-fixation`, "The OAuth Code Apigee Let Me Choose", Nikita
Markevich, published 2026-10-30, updated 2026-11-16, product Google Cloud Apigee `1-17-0-apigee-6`, patched, bounty not
awarded. Read in full on 2026-12-12 before this file was written, which was the condition the row set: a class needs
steps before it is a class.

<!-- knowledge-class-axis:begin - generated by scripts/knowledge-class-axis.py from _knowledge/classes/PRIMITIVES.md; do not edit -->
## 6. The class-axis rows for this family

The axis holds 1 row for this class. Generated from `_knowledge/classes/PRIMITIVES.md` so a lane
does not have to know the axis to find them; the sections above teach how to work them, and each
row's own `Tested against` cell says what has been measured on it.

- `C73` - authn / OAuth authorization server - An OAuth authorization server that can import an authorization code from another system, where the policy element that names the source is absent and the implementation falls back to a fixed request parameter, so the caller chooses the code

<!-- knowledge-class-axis:end -->
