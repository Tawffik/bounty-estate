---
name: android-exported-components
description: Use when the target ships an Android app, and the question is which components another installed app can start and what each one does with the intent it receives.
triggers: [android, apk, exported activity, exported service, broadcast receiver, content provider, intent redirection, deeplink, adb]
class: [axis gap: API and mobile; CWE-923 and CWE-926 nearest]
owner: AT-06 class knowledge
used-by: api
feeds: [playbooks/idor-object-level.md, playbooks/csrf.md, playbooks/dom-xss.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/api-versioning.md]
---

# android-exported-components

An Android app is a set of components, and a component marked `exported` is a public API that any other app on the device
can call. It has no route, no header, no cookie and no token: the caller is another process and the request is an `Intent`
whose extras are attacker input. This file is the enumeration of those entry points and the question each one asks: what
does this component do with what it was handed.

## WHEN TO USE

- The programme has an Android app, and the APK is downloadable from a store or the programme's page.
- The app takes deep links, handles share intents, shows documents, opens a WebView, or has a PIN or biometric lock in
  front of its content.
- A component starts another component from a value in the intent (`startActivity(getIntent())`, a `PendingIntent`, a
  `setClassName` with a caller-supplied string), which is intent redirection.
- A third-party SDK ships a component, since the app inherits whatever the SDK exported.

## THE PRIMITIVE

The manifest declares each component's `exported` attribute and, optionally, a `permission` that the caller must hold. The
default changed in API 31: a component with an intent filter is exported unless it says otherwise. So the surface is:
every exported component, every intent filter, and every extra the component reads.

Two shapes matter and they are different findings:

- **the component does something privileged on a caller's say-so**, which is a missing authorization check with the
  caller's app as the principal: a WebView that loads a URL from an extra, an activity that shows a document from a
  `content://` URI the caller supplies, a receiver that performs an action;
- **intent redirection**, where the component takes an intent (or a component name, or a `PendingIntent`) from the caller
  and starts it, so a caller who cannot reach a non-exported activity can reach it through the exported one. That is the
  Element case below, and its consequence is the PIN screen being skipped.

## THE REAL CASE

**GHSA-j6pr-fpc8-q9vm, Element Android 1.4.3 to 1.6.10**: "Element Android versions 1.4.3 (released on 2022-09-10)
through 1.6.10 are vulnerable to intent redirection, allowing a third-party malicious application installed on the phone to
start any internal activity by passing some extra parameters. This could be exploited to make Element Android display an
arbitrary web page or bypass the PIN code protection." Fixed in 1.6.12, commit `5373425`, CWE-923 with CWE-940. Read at
https://github.com/element-hq/element-android/security/advisories/GHSA-j6pr-fpc8-q9vm with Shielder's own advisory at
https://www.shielder.com/advisories/element-android-intent-redirection/

The record names both consequences in one sentence, and they are the two the benchmark accepts: an arbitrary web page
inside the app's own WebView, which is the client-side class with a different transport, and the PIN screen bypassed, which
is the app's own lock defeated by an app that never learned the PIN. Neither needs the user to install anything but the
attacker's app.

## THE TEST

1. Get the APK and read the manifest before installing anything: `aapt dump xmltree app.apk AndroidManifest.xml` or
   `apkanalyzer manifest print app.apk`. Write the table: component, type, `exported`, `permission`, intent filters, and
   whether it is the app's own or an SDK's.
2. Install the app on a device or emulator you own, with a second app of your own to act as the caller. `adb shell am start`
   and `adb shell am broadcast` are the same request the caller makes, and step 2 is the baseline: each exported component
   started with no extras, recording what happens.
3. Extras arm: for each component that reads an extra, send the extra. The shapes worth one request each are a URL
   (`url`, `uri`, `link`), a `content://` URI, a component or class name, and a `PendingIntent`. Record what the app does,
   not what it logs.
4. Redirection arm, the Element shape: send the exported component an intent naming a **non-exported** activity, and read
   whether it starts. The non-exported activity is the control in the same run: `am start` on it directly is refused by the
   system, and through the exported component it must not be.
5. Lock arm, only where the app has a PIN or biometric gate: with the lock on, run step 4 against the activity behind the
   lock and record whether the content renders. A screenshot of the content behind a lock you set yourself is the artifact.
6. Provider arm: for each exported `ContentProvider`, read the URIs the app's own code uses and query one. A provider with
   no `path-permission` answers to any app, which is `playbooks/idor-object-level.md` with the filesystem as the object.
7. Stop at one component started by a caller app you wrote, on a device you own, with the consequence named.

**Artifact the attempt carries.** The manifest row (component, exported, permission), the `am start` or `am broadcast`
command with its extras, and what the app did: the screenshot of the page it loaded or the screen it should not have
reached, with the direct call refused beside it.

**Stop condition.** One component, on a device you own, with a build you installed, and a caller app you wrote. Never run
these arms against a real user's device, never publish an APK you modified, and where the only build available is the
store build of an app you cannot test without an account, the finding is written from the manifest with the arm recorded as
unmeasured and the blocker named.

## THE CONTROL

- **The direct call to the non-exported component.** `am start` on it from your caller app is refused by the system. That
  refusal is the positive answer, and the redirection arm is measured against it.
- **The same component with no extras.** Whatever it does normally is the baseline for what the extras changed.
- **A component that declares a `permission`.** Your caller app without that permission is refused, which proves the
  declaration is enforced and not decorative.
- **A component the manifest marks `exported="false"`.** Not a surface, and its presence in the list is a false positive.
- **The absent-extra control.** Send the component the intent with the interesting extra absent. If the absent, the
  attacker's and the app's own value all behave identically, the extra is not being read.

## FALSE POSITIVES

- **An exported launcher activity.** Every app has one; it is the app's front door.
- **A component that starts, reads its extra, and does nothing with it.** Read what the app rendered.
- **An exported component that requires a signature-level permission.** The declaration is the fix.
- **A deep link that opens the app's own public page.** That is the feature.
- **An intent redirection that only reaches components the caller could start anyway.**
- **A crash from a malformed extra.** A denial of service on your own device is not the class; the finding is the action
  the extra performs.
- **A vulnerability in the app's target SDK rather than the app**, unless the app's own manifest is what enables it.

## WHAT IT PAYS

The app's own lock bypassed, which is a security control the user relies on and programmes pay for; a WebView loaded with an
attacker's URL, which chains into the client-side family; and on a provider, another app's data. Element's record rates the
redirection High with CWE-923, and the reason it is High rather than Medium is the PIN bypass: the attacker's app needs no
permission, no account and no user interaction beyond the install.

## BENCHMARK

Accepted:

- The manifest row, the command, and the rendered result, with the direct call refused beside it.
- The consequence named in the app's terms: a page loaded, a lock skipped, a record read.
- A caller app of your own, so the principal is exact.
- For the provider arm, the URI queried and the record returned.

Rejected:

- "The activity is exported" with nothing sent to it.
- A component that starts and renders its own public screen.
- A crash as the finding.
- An exported component gated by a signature permission.
- A result reproduced only on a build you modified.

## SOURCES

- [S1] https://github.com/element-hq/element-android/security/advisories/GHSA-j6pr-fpc8-q9vm - Element Android 1.4.3 to
  1.6.10, intent redirection to any internal activity, arbitrary web page or PIN bypass; CWE-923, fixed in 1.6.12. Steps 4
  and 5 and the artifact line.
- [S2] https://www.shielder.com/advisories/element-android-intent-redirection/ - the researcher's own advisory for the same
  case, which is where the extra parameters are named.
- [S3] https://developer.android.com/privacy-and-security/risks/intent-redirection - the platform's own description of the
  redirection shape and the API-31 export default, which is what step 1's manifest table is read against.
- [I] Estate: no Android build was in scope on this estate as of 2026-12-10, and `app.superdrug.com` is a web storefront
  rather than a packaged app, so this class is unmeasured here rather than absent. The first request is step 1 on a store
  listing, which needs no account.
