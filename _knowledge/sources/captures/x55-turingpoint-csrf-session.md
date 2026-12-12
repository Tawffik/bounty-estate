# X55 - Bulwark Webmail: a foreign site overwrites the victim's session cookie (TP-2026-104)
fetched 2026-12-07 16:19 EET from https://turingpoint.de/en/advisories/tp-2026-104/

Bulwark Webmail: A Foreign Site Overwrites the Victim's Session Cookie — turingpoint.de
https://turingpoint.de/en/advisories/tp-2026-104/

![](https://turingpoint.de/media/Kanal_Neu_poster.webp)

# Bulwark Webmail: A Foreign Site Overwrites the Victim's Session Cookie

`POST /api/auth/session` writes the session cookie from an unauthenticated request body and carries no CSRF check

Advisory ID: TP-2026-104
Product: Bulwark Webmail (web interface for the Stalwart mail server, Next.js)
Vulnerability type: Cross-site request forgery (CWE-352)
CVE: requested on 19 September 2026 (GitHub CNA), assignment pending
CVSS 3.1: 6.3 (Medium) · `CVSS:3.1/AV:N/AC:L/PR:N/UI:R/S:U/C:L/I:L/A:L`
Affected versions: 1.3.0 bis 1.9.2
Vendor advisory: GHSA-qvr9-m8cq-7wvg
Fixed in: 1.10.0
Reported: 16 September 2026

## Summary

The endpoint that sets the webmail session cookie takes its content from the body of an unauthenticated request and does not check whether the request comes from its own site. A form on a foreign site produces, with the right encoding type, a body the server parses as JSON. Any site thereby overwrites a signed-in victim's cookie with credentials the attacker chooses. Since the handler skips the upstream re-fetch for an administrator-configured server address, those credentials need not even be valid. The sidebar display stays unchanged, because the identity in browser storage is untouched.

## Root cause

`POST /api/auth/session` writes the session cookie from the request body and carries no check on the request's origin at all. The PUT method in the same file is gated by a triple assertion on the `Sec-Fetch` headers, and the admin surface ships its own helper for same-origin checking; neither reaches any of the nine POST handlers under `/api/auth/`. A form with the encoding type `text/plain` produces a body that `request.json()` parses, so the request goes through without a preflight. The default `cookieSameSite: 'lax'` (`lib/oauth/cookie-config.ts:6`) does not stop it, because the cookie is written by a `Set-Cookie` on a top-level navigation rather than read from one. Three of the ungated routes write identity cookies, namely `/api/auth/session`, `/api/auth/stalwart-context` and `/api/auth/totp-token-exchange`.

## Proof of Concept

```
<!-- foreign site, visited by the signed-in victim -->
<form action="https://webmail.example/api/auth/session"
      method="POST" enctype="text/plain">
  <input name='{"username":"attacker@example.org","serverUrl":"'
         value='<the configured server>","x":"}'>
</form>
<script>document.forms[0].submit()</script>

<!-- the body is parsed as JSON and the server sets the session
     cookie to the attacker's mailbox. -->

```

The session-fixation variant requires the victim to be signed in; the denial variant needs only an open browser. The remember-me option is not required: the normal login writes this cookie only when it is ticked, while the attack writes it unconditionally.

## Impact

- Any site makes the signed-in victim's browser hold a thirty-day session for the attacker's mailbox.
- Everything the victim writes or files afterwards lands in the attacker's mailbox, while the sidebar still shows their own address.
- Denial of service through a cookie with no valid mailbox, for which an open browser suffices.
- Two further ungated routes write identity cookies as well.

## References

- Vendor advisory: GHSA-qvr9-m8cq-7wvg
- Fix release: Bulwark Webmail 1.10.0

## Is Something Like This in Your Software?

Our team found this vulnerability in the course of its work. Have your applications tested by the same specialists, with a penetration test from turingpoint.

Request a Pentest

```json
{"@context":"https://schema.org","@type":"Organization","@id":"https://turingpoint.de/#organization","name":"turingpoint GmbH","url":"https://turingpoint.de","logo":{"@type":"ImageObject","url":"https://turingpoint.de/media/logo_screen_11e8223c90.png","width":1280,"height":624},"description":"Cyber security consulting - boutique consultancy focused on IT security","address":{"@type":"PostalAddress","streetAddress":"Neuer Wall 80","postalCode":"20354","addressLocality":"Hamburg","addressCountry":"DE"},"email":"hello@turingpoint.de","telephone":"+49 40 52477883","sameAs":["https://www.linkedin.com/company/turingpoint/","https://www.xing.com/pages/turingpointgmbh","https://www.youtube.com/@turingpointde","https://github.com/turingpointde"],"knowsAbout":["Penetration Testing","Red Teaming","Cloud Security","ISO 27001","Information Security Management System (ISMS)","Vulnerability Management","Application Security","DevSecOps","Security Awareness","AI Security"]}
{"@context":"https://schema.org","@type":"WebSite","name":"turingpoint","url":"https://turingpoint.de","inLanguage":["de-DE","en-US"],"publisher":{"@type":"Organization","@id":"https://turingpoint.de/#organization","name":"turingpoint GmbH"}}
{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":"https://turingpoint.de/en/"},{"@type":"ListItem","position":2,"name":"Advisories","item":"https://turingpoint.de/en/advisories/"},{"@type":"ListItem","position":3,"name":"Bulwark Webmail: Foreign Site Overwrites Session Cookie","item":"https://turingpoint.de/en/advisories/tp-2026-104/"}]}
{"@context":"https://schema.org","@type":"TechArticle","headline":"Bulwark Webmail: A Foreign Site Overwrites the Victim's Session Cookie","description":"TP-2026-104: `POST /api/auth/session` writes the session cookie from an unauthenticated request body and carries no CSRF check","url":"https://turingpoint.de/en/advisories/tp-2026-104/","image":{"@type":"ImageObject","url":"https://turingpoint.de/images/og-image.png","width":1200,"height":630},"inLanguage":"en-US","datePublished":"2026-09-16","dateModified":"2026-09-16","keywords":"requested, Bulwark Webmail","author":{"@type":"Organization","@id":"https://turingpoint.de/#organization","name":"turingpoint GmbH","logo":{"@type":"ImageObject","url":"https://turingpoint.de/media/logo_screen_11e8223c90.png","width":1280,"height":624}},"publisher":{"@type":"Organization","@id":"https://turingpoint.de/#organization","name":"turingpoint GmbH","logo":{"@type":"ImageObject","url":"https://turingpoint.de/media/logo_screen_11e8223c90.png","width":1280,"height":624}},"mainEntityOfPage":{"@type":"WebPage","@id":"https://turingpoint.de/en/advisories/tp-2026-104/"}}

```

