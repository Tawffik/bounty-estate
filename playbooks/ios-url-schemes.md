---
name: ios-url-schemes
description: Use when an iOS app registers a custom URL scheme or handles a universal link, and the question is what the URL it receives can make the app do, and who else on the device can register the same scheme.
triggers: [ios, url scheme, custom scheme, universal link, deeplink, CFBundleURLSchemes, associated domains, x-callback]
class: [axis gap: API and mobile; CWE-939 and CWE-940 nearest]
owner: AT-06 class knowledge
used-by: api
feeds: [playbooks/csrf.md, playbooks/open-redirect.md, playbooks/idor-object-level.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/csrf.md]
---

# ios-url-schemes

A custom URL scheme is a name in a global namespace with no owner. Any app can declare `myapp://`, and iOS decides which
one answers; the system does not verify that the app being launched is the app the URL meant. So every parameter a scheme
carries is a parameter an attacker's app can read by claiming the scheme first, and every action a scheme performs is an
action another app can trigger. Universal links exist because of this, and the class is the gap between what an app
registered and what it trusts the URL for.

## WHEN TO USE

- The app's `Info.plist` declares `CFBundleURLSchemes`, or the project has an associated-domains entitlement.
- A flow hands a token, a code, a session or a password reset through a URL the app receives.
- A URL parameter names a host, a path, a file or an action the app performs.
- An SDK registers its own scheme, which the app then inherits.

## THE PRIMITIVE

Two questions, and the second is the one that gets missed.

**Who can answer.** A scheme is claimable by any app on the device, and two apps claiming it is a race the system resolves
without telling the user. A token delivered over a custom scheme is therefore readable by a hostile app that registered the
scheme and was installed first, which is URL scheme hijacking. A universal link does not have this problem because the
domain proves the association, which is why the fix for the class is universal links and not a better parser.

**What the URL can do.** The handler parses a URL whose every component is attacker input. The shapes worth a request: a
`url` or `redirect` parameter the app opens in a WebView, a `token` or `code` parameter the app accepts as a session, a
`host` parameter used for an API base, and an action parameter that performs a state change without confirmation.

## THE REAL CASE

**CVE-2021-43192, JetBrains YouTrack Mobile before 2021.2**: "In JetBrains YouTrack Mobile before 2021.2, iOS URL scheme
hijacking is possible." The CNA record is short, and the vendor's own bulletin is where the fix is described, in the Q3 2021
security bulletin. Read at https://cveawg.mitre.org/api/cve/CVE-2021-43192 and at
https://blog.jetbrains.com/blog/2021/11/08/jetbrains-security-bulletin-q3-2021/

The record is thin on purpose and the file says so rather than dressing it up: it establishes that a shipping product had
the class and fixed it, which is what a lane needs to justify the arm, and it does not carry a proof of concept. The
procedure below is therefore built from the platform's own model of schemes and universal links rather than from the
record's steps, and the record is cited for the class existing in a real product, not for a technique.

## THE TEST

1. Read what the app registered: the `Info.plist` from the IPA for `CFBundleURLSchemes` and the entitlements for
   `com.apple.developer.associated-domains`. Write the table: scheme, the handler's expected parameters, and whether the
   same flow exists as a universal link.
2. Baseline on a device or simulator you own: `xcrun simctl openurl booted "myapp://path?param=value"` with the app's own
   values, and record what it renders. That is the control for every arm.
3. Claim arm, the hijacking shape: install a harness app of your own that declares the same scheme, then trigger the flow
   that hands a token over the scheme (a sign-in, a password reset, a share callback) and read the URL in the harness. A
   token arriving in your harness is the finding, and the app's own receipt of the same token is the control.
4. Parameter arm: for each parameter the handler reads, send the shape it should refuse. A `url`/`redirect` parameter with
   `https://zqx7.example/` in a WebView, a `host` parameter pointed at a domain you control, and an action parameter that
   changes state. Record what rendered or what changed.
5. Universal-link arm: repeat step 3 on the https link the app associates with. A token delivered over the universal link
   that your harness cannot intercept is the fix working, and it is worth recording because it names the remedy.
6. Stop at one token read in your own harness, or one action the URL performed, on a device you own.

**Artifact the attempt carries.** The `Info.plist` row, the URL that carried the token or the action, and the result: the
token in your harness's log or the screen the URL produced, with the app's own legitimate run beside it.

**Stop condition.** One URL, on a device you own, with a harness app you wrote and an account you own. Never claim a real
user's scheme, never leave the harness installed on a shared device, and never use a token you intercepted for anything
beyond proving it arrived.

## THE CONTROL

- **The app's own run of the same flow.** The legitimate token arrives in the app. The arm's value is that it also arrives
  somewhere else.
- **A universal link for the same flow.** It cannot be intercepted by a harness, which is the positive answer that names the
  remedy.
- **The scheme URL with the token parameter absent.** If the absent, the app's own and the attacker's URL all behave the
  same, the handler is not reading the token.
- **A handler that asks the user to confirm before acting.** That is the design, and the finding has to be the action that
  skips it.
- **The app not installed.** `simctl openurl` on an unregistered scheme does nothing, which tells you the harness is what
  answered, not the app.

## FALSE POSITIVES

- **A scheme that only opens the app's own public screen.** That is the feature.
- **A scheme URL that the app rejects because it does not parse.** The handler is validating.
- **A token in the URL that the app immediately exchanges for its own and never trusts again.** Read what the token can do
  before calling it a session.
- **A harness that received a token the app also rejected.** The token was invalid; the finding is the transport.
- **An SDK's scheme that carries nothing but an SDK identifier.**
- **A universal link that the harness cannot claim, filed as "not vulnerable".** That is the fix, and it is the control.

## WHAT IT PAYS

Session theft with no user interaction beyond opening a link or signing in on a device with a hostile app installed, which
is a real-world attack on high-value apps and pays accordingly. The parameter arm is cheaper and pays less: an open redirect
or a WebView load inside the app is the client-side family with a different transport. The claim arm is the one worth the
time, because the token crosses the wire the app itself chose.

## BENCHMARK

Accepted:

- The `Info.plist` declaration, the URL, and the token or action in your own harness.
- The legitimate run beside the intercepted one.
- The universal-link control, because it names the remedy.
- A statement of what the token could do, not only that it arrived.

Rejected:

- "The app registers a custom scheme", with nothing captured.
- A token that the app rejected.
- An open redirect inside the app claimed as session theft.
- A harness result on a device you do not control.
- A universal link claimed as interceptable.

## SOURCES

- [S1] https://cveawg.mitre.org/api/cve/CVE-2021-43192 - JetBrains YouTrack Mobile before 2021.2, iOS URL scheme
  hijacking. The CNA record, cited for the class in a shipping product; it carries no proof of concept, which this file says
  rather than implies.
- [S2] https://blog.jetbrains.com/blog/2021/11/08/jetbrains-security-bulletin-q3-2021/ - the vendor's bulletin, where the
  fix is described.
- [S3] https://developer.apple.com/documentation/xcode/defining-a-custom-url-scheme-for-your-app - the platform's own
  statement that a scheme is not owned by the declaring app, which is the primitive.
- [I] Estate: no iOS build was in scope on this estate as of 2026-12-10, so this class is unmeasured here rather than
  absent. The first request is step 1 against a store listing's IPA, which needs no account.
