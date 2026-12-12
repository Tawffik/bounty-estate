fetched 2026-12-07 by the stack library lane, public source, no request to a target host (recorded in `_knowledge/sources/SOURCES.md`, X35)

committed 2026-12-07 (fetch time not recorded; the date is the file's first commit)

[1] GHSA-7j23-rprg-3g5q: Immich OAuth Account Takeover | Brickell Tech — brickell-tech.com (2026-11-12)
https://brickell-tech.com/blog/immich-oauth-state-cookie-account-takeover-ghsa-7j23-rprg-3g5q

GHSA-7j23-rprg-3g5q: Immich OAuth Account Takeover | Brickell Tech

# Bring Your Own State: Immich OAuth Account Takeover (GHSA-7j23-rprg-3g5q)

 Elias Hasas · November 12, 2026 · 7 min read 

Immich is a self-hosted photo and video library. Administrators can turn on OAuth login against an OpenID Connect provider, and once that’s on, a signed-in user can link their Immich account to an identity at the provider from the account settings page. After the link, signing in at the provider signs them in to that Immich account.

That linking step has been attacked before. CVE-2025-43856, fixed in v1.132.0 in April 2025, was a login CSRF: Immich never checked the OAuth `state` parameter, so an attacker could send a signed-in victim a callback URL carrying the attacker’s own authorization code, and the victim’s browser would link the attacker’s identity to the victim’s account. The fix added a `state` check and PKCE.

On 6 September we reported to Immich that the check could be passed with a `state` the attacker picked. The value it compared against came from a cookie, and an unauthenticated endpoint would set that cookie to whatever the caller asked for. Where the identity provider doesn’t advertise PKCE support, an attacker with an ordinary account at the provider could take over any Immich account, the admin’s included.

- Advisory: GHSA-7j23-rprg-3g5q, published 10 November 2026
- Severity: CVSS 3.1 7.5 (High), `AV:N/AC:H/PR:N/UI:R/S:U/C:H/I:H/A:H`
- Affected: Immich up to and including v3.3.6
- Fixed in: v3.4.0, released 10 November 2026, by PR #32600
- Credit: zer0d4y5 (Elias Hasas, Brickell Technologies) as reporter

No CVE has been assigned yet. We’ll add it here when it is.

## Where the cookies come from

The CVE-2025-43856 fix landed in commit `b7a0cf2`. It made the server generate a random `state` and a PKCE code verifier when a login starts, store both in cookies named `immich_oauth_state` and `immich_oauth_code_verifier`, and check them when the flow comes back. The same commit also let the caller supply its own `state` and `codeChallenge`, because the mobile app runs the flow on the device: it generates both values, sends only the challenge to the server, and returns `state` and the verifier in the callback request body. That part is fine, and mobile never reads the cookies.

The trouble was that the server wrote the caller’s values into the cookies too. `POST /api/oauth/authorize` needs no authentication. In v3.1.0, the version we tested, `server/src/repositories/oauth.repository.ts` let a supplied `state` win over the random one, and a supplied challenge left the verifier as `null`:

```
async authorize(config: OAuthConfig, redirectUrl: string, state?: string, codeChallenge?: string) {
  const client = await this.getClient(config);
  state ??= randomState();

  let codeVerifier: string | null;
  if (codeChallenge) {
    codeVerifier = null;
  } else {
    codeVerifier = randomPKCECodeVerifier();
    codeChallenge = await calculatePKCECodeChallenge(codeVerifier);
  }
  // ...
```

The controller then put both values in cookies on the response, whatever their origin:

```
values: [
  { key: ImmichCookie.OAuthState, value: state },
  { key: ImmichCookie.OAuthCodeVerifier, value: codeVerifier },
],
```

`respondWithCookie` in `server/src/utils/response.ts` sets these with `path: '/'`, `sameSite: 'lax'`, `httpOnly: true` and a 400-day lifetime. Express serialises a non-string cookie value as `'j:' + JSON.stringify(value)`, so a `null` verifier went out as the six-character string `j:null`.

`POST /api/oauth/link` is the endpoint that does the linking. In `server/src/services/auth.service.ts` it falls back to the cookies when the request body doesn’t carry the values, and it only checks that they aren’t empty:

```
const expectedState = dto.state ?? this.getCookieOauthState(headers);
if (!expectedState?.length) {
  throw new BadRequestException('OAuth state is missing');
}

const codeVerifier = dto.codeVerifier ?? this.getCookieCodeVerifier(headers);
if (!codeVerifier?.length) {
  throw new BadRequestException('OAuth code verifier is missing');
}
```

`j:null` isn’t empty. Neither cookie was tied to the session or the user, so the check proved only that the browser had at some point received a response from `/authorize`, which says nothing about who asked for it. The one other gate rejects an identity that’s already linked to a different Immich user. A victim’s existing link didn’t count against the attacker, and `link` overwrote it.

The web app does the rest without the victim doing anything. `OauthSettings.svelte` calls `oauth.link(location)` on mount whenever the URL has a `code=` parameter, and `oauth.link` sends only `{ url: location.href }`, so the server reads `state` and the verifier from the cookies.

## The attack

We ran the whole chain on a fresh v3.1.0 instance from the official container images, with OAuth enabled and `https:// /user-settings` registered as a redirect URI, which Immich’s documentation tells administrators to do. The victim was signed in, and the attacker had an ordinary account at the same identity provider.

The attacker first plants the cookies. The request carries no credentials:

```
POST /api/oauth/authorize
{"redirectUri":"https://immich.example/user-settings",
 "state":"zz-attacker-state",
 "codeChallenge":"k_T62Z7cZzRuIxSs9OucFDXFcmjSudQncD00laiXpng"}

HTTP/1.1 201 Created
two cookies come back on the 201, both HttpOnly, SameSite=Lax, Max-Age 34560000, Path=/
  immich_oauth_state          - the caller's chosen value, which is the bug
  immich_oauth_code_verifier  - set to a null-encoded value by the same endpoint
```

The challenge is `S256("j:null")`. In a real attack this request is a cross-site top-level form POST, so the cookies land in the victim’s browser. `SameSite=Lax` limits when a browser sends a cookie, and it doesn’t stop one being set by the response to a top-level navigation. The API uses NestJS’s default body parsers, which accept form-encoded bodies as well as JSON, so a plain HTML form should be able to carry the three fields. We didn’t run this cross-site step in a browser; what we did confirm is that the server returns the `Set-Cookie` headers above to anyone who sends the request.

Next, the attacker signs in at the identity provider as themselves, with `redirect_uri` pointing at `/user-settings` and `state=zz-attacker-state`, and stops before the redirect so the authorization code stays unspent. They then get the victim to open `https://immich.example/user-settings?code= &state=zz-attacker-state&iss=...`.

As a control we sent the link request with the victim’s session and no planted cookies. It failed, because the CVE-2025-43856 check was doing its job:

```
POST /api/oauth/link   (victim session, no oauth cookies)
HTTP 400  {"message":"OAuth state is missing"}
```

The same request with the two cookies added succeeded:

```
POST /api/oauth/link   (victim session + immich_oauth_state=zz-attacker-state,
                        immich_oauth_code_verifier=j%3Anull)
HTTP 200  {"email":"[email protected]", ... ,"oauthId":"mallory"}
```

In the database the victim’s account went from having no OAuth identity to `oauthId = mallory`. The attacker then clicked the normal OAuth login button and signed in at the provider as themselves. `POST /api/oauth/callback` answered with `"userEmail": "[email protected]"`, and `GET /api/users/me` with the returned token showed the victim’s account. From there the attacker could read the victim’s assets and create an API key with `"permissions":["all"]`, which keeps working after the victim logs out or changes their password.

We repeated it against the instance admin and got `isAdmin=true` and a working `GET /api/admin/users`.

The attacker gets the library, shared albums, partner shares and settings. They don’t get the password or the PIN, so the locked folder stays locked: changing the password still asks for the current one, and unlocking a session still asks for the PIN.

## Which deployments are affected

PKCE decides whether this works. The planted verifier is always the constant `j:null`. An attacker can’t plant a verifier of legal length, because leaving out `codeChallenge` makes the server generate a verifier the attacker never sees, and supplying one pins the cookie to `j:null`.

If the provider’s discovery document advertises `code_challenge_methods_supported`, Immich sends the verifier at the token exchange. We tried this two ways, once with the attacker’s code not bound to PKCE and once bound to `S256("j:null")`. The provider rejected both with `code_verifier must be a string with a minimum length of 43 characters`, the minimum RFC 7636 section 4.1 sets, and the victim’s account stayed unlinked. Keycloak, Authelia, Authentik and Google all advertise S256.

If the provider doesn’t advertise it, Immich sends no verifier at all (`supportsPKCE() ? codeVerifier : undefined`), and the exchange succeeds. Microsoft Entra ID is one such provider; Immich’s own PR #18725 says Entra supports PKCE but leaves `code_challenge_methods_supported` out of its discovery document. Our lab provider was Immich’s own e2e auth server (`packages/e2e-auth-server`, oidc-provider v9) with that field removed from discovery to stand in for Entra. We didn’t test against Entra itself.

Beyond that, the instance needs OAuth turned on, which isn’t the default, `/user-settings` registered as a redirect URI, and one click from a signed-in victim. Immich rated CVE-2025-43856 Critical at 9.0. This one sits lower because it needs the victim’s click and a provider that doesn’t advertise PKCE.

The vulnerable code went in with the CVE-2025-43856 fix, so it has been in every release from v1.132.0 on. The advisory lists everything up to v3.3.6, and we tested only v3.1.0.

## The fix

PR #32600, merged on 20 October and released in v3.4.0, makes two small changes. The controller no longer writes a state cookie when the caller supplied the state:

```
{ key: ImmichCookie.OAuthState, value: dto.state ? null : state },
```

And `respondWithCookie` now skips any `null` value instead of serialising it, which removes the `j:null` verifier cookie:

```
for (const { key, value } of values) {
  if (value === null) {
    continue;
  }
  // ...
```

The cookies now only ever hold values the server generated, and the mobile app is unaffected because it already returns its own values in the callback body. That was the smallest fix we suggested. We also suggested keying the pending state to the session instead of a cookie, and asking the user to re-authenticate before an existing OAuth link is replaced. `link` in v3.4.0 still reads the cookies and still overwrites an existing link.

We haven’t retested v3.4.0. The description of the fix above comes from the PR and the v3.4.0 source.

## What to do

Upgrade to v3.4.0 or later. The advisory doesn’t list a workaround, and we haven’t tested one.

To look for past use, compare each user’s OAuth identity with the account it’s linked to. In the database that’s the `oauthId` column on the `user` table. An `oauthId` that belongs to someone other than the account’s owner is the sign to look for, and so is an API key with the `all` permission that the user didn’t create.

## Disclosure timeline

- 23 April 2025: commit `b7a0cf2`, the CVE-2025-43856 fix, adds the state and verifier cookies and caller-supplied `state` and `codeChallenge`; released the same day in v1.132.0
- 6 September 2026: we reported the issue through GitHub’s private vulnerability reporting
- 20 October 2026: PR #32600 merged
- 10 November 2026: Immich v3.4.0 released and GHSA-7j23-rprg-3g5q published
- 12 November 2026: this post

Written by

Elias Hasas

GXPN · GMOB · CSAP · CySA+ · Security+ · CEH · eCPPT · eJPT

- contact@brickell-tech.com
- Miami, FL. Serving South Florida
