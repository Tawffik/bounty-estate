---
name: certificate-pinning
description: Use when the question is what a mobile app actually trusts on the wire - a pin that is absent, declared and never enforced, or shipped inside a third-party SDK - and whether what crosses it is worth the finding.
triggers: [certificate pinning, ssl pinning, tls, mitm, proxy, network security config, trust manager, webview, okhttp]
class: [axis gap: API and mobile; CWE-295 nearest]
owner: AT-06 class knowledge
used-by: api
feeds: [playbooks/header-and-log-injection.md, playbooks/jwt-session.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/api-contract-first.md]
---

# certificate-pinning

Pinning is the app's own answer to "who is allowed to answer for this host", and it is a client-side control, which means
it can be absent, declared and not enforced, or enforced in a library the app does not own. The class is what the app
trusts, and the finding is what crosses the wire once it trusts the wrong thing.

This file is deliberately blunt about the last part: **"no pinning" is not a finding on its own.** Most programmes reject
it. It becomes one when a credential or personal data crosses the connection and the programme's policy accepts a
man-in-the-middle as in scope, and the file's benchmark is written to enforce that.

## WHEN TO USE

- The programme has a mobile app and its policy names MITM, traffic interception or "mobile application" testing.
- The app carries a session token, a password, a card, or personal data on a request you can see.
- The manifest or the project declares pinning (`network_security_config.xml`, `TrustManager`, OkHttp `CertificatePinner`,
  an `NSAppTransportSecurity` exception), which is the case where declared and enforced can disagree.
- A third-party SDK in the app does its own HTTP, since the app inherits its transport.

## THE PRIMITIVE

Three ways the control fails, and they are different findings:

- **absent**: the app trusts the system store, so a CA the user installs is trusted. On a device the user controls that is
  a configuration, not a vulnerability, which is why the benchmark is strict;
- **declared and not enforced**: the pin is in the code but a fallback path, a WebView, a debug build type or a
  `network_security_config` exception leaves a route that accepts anything. This is a real defect and it is what a code
  read finds;
- **shipped in an SDK**: the app's own client is fine and the SDK's client is not, which is the ThreatMetrix case below and
  the reason a lane reads the dependency list rather than only the app's own networking code.

The test is one connection through a proxy whose CA you installed, plus the control connection the app does validate, so
that "the app talked to my proxy" is separated from "the app talks to everything through my proxy".

## THE REAL CASE

**VU#767208, ThreatMetrix SDK for iOS before 3.2**: "On the iOS platform, the ThreatMetrix SDK versions prior to 3.2 fail
to validate SSL certificates provided by HTTPS connections, which may allow an attacker to perform a man-in-the-middle
(MITM) attack." The note adds that the SDK is "a security library for mobile applications, which aims to provide fraud
prevention and device identity capabilities", that an affected application "will communicate with
https://h-sdk.online-metrix.net, regardless of whether the connection is secure or not", and the vendor's statement is
that the issue was resolved in 3.2, with every embedding app needing to be rebuilt against it. CVSS base 4.8. Read at
https://www.kb.cert.org/vuls/id/767208

Two things in that record are the reason this class belongs in a library about money: the component that failed was a
**fraud-prevention SDK**, so the traffic that became interceptable was the device-identity and risk data a merchant relies
on, and the fix was not in any app the merchant wrote. A lane testing the app's own networking code would have found nothing.

## THE TEST

1. Read the trust configuration before installing: the IPA or APK for `NSAppTransportSecurity`, `network_security_config.xml`,
   `TrustManager` and `CertificatePinner` usage, and the dependency list for HTTP clients. Record which host each control
   covers, because a pin on one host says nothing about the rest.
2. Baseline: run the app through a proxy with your CA installed, on a device you own, signed in as an account you own.
   Record which connections complete and which are refused. That list is the control for every arm.
3. Declared-not-enforced arm: for each host the code pins, find the route that bypasses the pin (a WebView, a second client,
   a debug build type, an exception list) and send a request on it. A host that is pinned in code and interceptable in
   practice is the finding.
4. SDK arm, the ThreatMetrix shape: for each third-party SDK that talks to the network, identify its endpoint from the
   proxy log and check whether it validates. An SDK endpoint completing through your CA while the app's own host refuses is
   the class, and the artifact is the two lines side by side.
5. Value arm: on the connection that completed, name what crossed it. A session token, a password, personal data, or the
   SDK's own risk payload. This arm is what decides whether the finding is payable, and it is not optional.
6. Stop at one connection through your proxy whose payload you can name, with the refused control connection beside it.

**Artifact the attempt carries.** The proxy log line for the completed connection, the refused control line for the host
that does validate, and the payload field that crossed: named, not quoted.

**Stop condition.** One connection, on a device you own, with an account you own, and one field named. Never intercept a
real user's session, never install a CA on a device you do not own, and never use an intercepted credential beyond proving
it crossed.

## THE CONTROL

- **A host the app does validate.** It refuses your CA in the same run, which proves the proxy is working and the app's
  trust decisions are being exercised.
- **The same request without the proxy.** It succeeds, so the failure is the interception and not the app being broken.
- **A build you compiled yourself with pinning on.** The positive answer, and the one a programme will ask for.
- **The absent-pin control.** Read the configuration first: where nothing declares a pin, the finding is "absent", and the
  benchmark says what that is worth.
- **The SDK endpoint beside the app's own.** Two lines from one proxy log, which is what makes the SDK arm a finding rather
  than a configuration note.

## FALSE POSITIVES

- **No pinning at all, with nothing sensitive on the wire.** The common case, and not a finding on most programmes.
- **A CA installed by the user, on a device the user controls.** That is the threat model the platform accepts.
- **A pin that refuses your CA.** The control working.
- **A certificate error that is a misconfiguration of your proxy** rather than the app's trust decision. The unproxied
  request proves it.
- **A debug build that accepts anything.** A release build is the target, and a debug-only bypass is not the app's
  transport.
- **An SDK endpoint that carries only a version check.** Name what crossed before calling it data exposure.
- **A pin on the API host with the WebView unpinned, filed as one finding.** It is two, and the WebView is the client-side
  family.

## WHAT IT PAYS

Usually nothing on its own, and this file would be dishonest if it said otherwise: "no certificate pinning" is a
configuration observation that most programmes close as informational. It pays when the connection carries a credential or
personal data and the programme's policy names MITM, which is the case on a mature mobile programme; and it pays most when
the failure is in an SDK, because the report is then about every app that embedded it, which is what made the ThreatMetrix
note worth a CERT advisory and a vendor rebuild.

## BENCHMARK

Accepted:

- The completed connection, the refused control, and the payload field that crossed, named.
- The configuration that declared the pin and the route that bypassed it.
- For the SDK arm, the SDK's endpoint and the app's own host in the same proxy log.
- A release build as the target.

Rejected:

- "No pinning" with nothing on the wire.
- A debug build's bypass.
- A CA-installed-device observation with no payload.
- A certificate error caused by the proxy.
- A pin that refused the proxy, filed as a finding.

## SOURCES

- [S1] https://www.kb.cert.org/vuls/id/767208 - VU#767208, ThreatMetrix SDK for iOS before 3.2 does not validate SSL
  certificates, in a fraud-prevention library embedded by other apps; CVSS base 4.8, vendor statement in the note. Step 4,
  the value arm, and the benchmark's SDK line.
- [S2] https://developer.android.com/privacy-and-security/security-config - the network security configuration model,
  which is what step 1 reads and what "declared and not enforced" is measured against.
- [S3] https://developer.apple.com/documentation/bundleresources/information-property-list/nsapptransportsecurity - the iOS
  side of the same read, including the exception keys a lane looks for.
- [I] Estate: the estate's mobile surface was not in scope as of 2026-12-10, so this class is unmeasured here rather than
  absent. The first request is step 1 on a store listing's build, which needs no account and no device you do not own.
