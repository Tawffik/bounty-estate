# Playbook: mobile

**Researched 2026-12-06.** Stale when Expo ships a new SDK, or when the New Architecture stops being the default in React Native.

## 1. State of the art, December 2026

### Numbers we work from

| Metric | Number | Grade | Source |
| --- | --- | --- | --- |
| App Store submissions rejected, 2025 | 2,093,244 of 9,100,620 (23.0%) | [V] | https://asksami.app/stats/app-stores (from Apple's App Store Transparency Report) |
| Top rejection cause | app completeness: reviewer cannot log in, backend down, purchases broken | [V] | https://spreadcast.app/resources/app-store-rejection-reasons |
| Expo SDK 58 release date and iOS 27 requirement | 15 October 2026, scene-based UIKit life cycle, RN 0.88 | [R] | https://dev.to/mango7777/how-to-upgrade-your-app-to-expo-sdk-58-ios-27-scene-life-cycle-react-native-088-and-the-breaking-5083 |

Nearly one in four submissions is rejected, and the top cause is a build that does not work when a stranger opens it.
That is exactly what device verification prevents, which is why section 5 of this file is uncomfortable reading. [J]


**What moved fast: two Expo SDKs in five months, and a platform-mandated architecture change.**

- **Expo SDK 58** (15 October 2026) is built for iOS 27, which requires Apple's scene-based UIKit life cycle, and moves
  React Native from 0.86 to 0.88. It is explicitly not a routine bump: several defaults change.
  https://dev.to/mango7777/how-to-upgrade-your-app-to-expo-sdk-58-ios-27-scene-life-cycle-react-native-088-and-the-breaking-5083
- **Expo SDK 56** (22 May 2026) was RN 0.85, React 19.2, Android API 36, Xcode 26.4.
  https://expo.dev/blog/upgrading-to-sdk-56
- **The New Architecture is the baseline**: no async serialised bridge; the old architecture is legacy.
  https://www.usereactnative.dev/articles/understanding-react-native-new-architecture-2026
- **Hermes V1** and the rest of the 2026 runtime picture. https://www.ditto.com/blog/the-state-of-react-native-in-2026

**The trade-off.** Expo buys speed, OTA updates and a managed build; a bare native project buys control over the parts stores reject. Choose Expo unless a native module or a store rule forces the other.

**Now outdated.** Pinning an old SDK "for stability" past its support window. Testing only in an emulator. Ignoring the
iOS scene life cycle, which breaks state restoration on iOS 27.

**What this means for us.** Our two apps were built before SDK 58 and have never been run on a device. An upgrade now is a
migration, not a bump.

## 2. What excellent looks like

- **Verified on a device, not in a simulator.** Release build, signed, installed, cold-started, backgrounded, killed and
  reopened.
- **Signing continuity.** A keystore that survives the machine, documented, and a release that installs over the last one.
- **Offline and bad network as normal.** Cached reads, queued writes, an honest "not saved yet" state.
- **Permissions asked in context.** Never on first launch, never twice, always with a reason.
- **Store-ready before it is finished.** Listing text, screenshots per device size, privacy answers, and a version scheme.
- **RTL and Arabic typography on device**, with real content and system font fallbacks.

## 3. Tools, compared

**The rule for this section.** Which tool, what it costs, what it finds that the others miss, and on what evidence. A cost is the vendor's own page or the project's own licence, read on the date shown. A comparison that is our reasoning rather than a documented difference carries [J].

| Tool | Cost | What it finds that the others miss | Evidence | Where it loses |
| --- | --- | --- | --- | --- |
| MobSF | free, GPL-3.0 | an automated static and dynamic triage of an APK or IPA in minutes: manifest, permissions, exported components, hardcoded strings, API endpoints | https://github.com/MobSF/Mobile-Security-Framework-MobSF | triage only; it flags, it does not prove, and its dynamic side needs a device or emulator |
| jadx | free, Apache-2.0 | readable decompiled Java and Kotlin, which is what turns a flagged string into a code path | https://github.com/skylot/jadx | obfuscated code defeats it, and it reads code rather than behaviour |
| apktool | free, Apache-2.0 | decoded resources and a rebuilt manifest, which is how a deep link or a network-security-config change is made visible | https://github.com/iBotPeaches/Apktool | resources only; no logic |
| Frida | free, LGPL-2.1 | runtime instrumentation, so it answers questions the code cannot: what is in memory, what the pinning check does when it passes | https://github.com/frida/frida | needs a rooted device or a repackaged app, and a script per question |
| objection | free, GPL-3.0 | Frida wrapped for the standard tasks (pinning bypass, storage inspection), so the common question takes a command instead of a script | https://github.com/sensepost/objection | it is Frida underneath, so it inherits every constraint |

**The winner, by job.** MobSF for the first twenty minutes on any app. jadx when a flagged endpoint needs a code path behind it. Frida only when the answer sits behind a runtime check, which is the case on most hardened apps.

**The discriminator.** Does the question need the code (static, jadx) or the running app's decisions (dynamic, Frida)? Starting with Frida on an app whose manifest already answers the question is the common waste.

**Held, not named.** Nothing installed. The box has 1 GB and no device, so the dynamic half is [PHONE] or [RENT]; the static half (MobSF, jadx, apktool) runs here.

**Unsourced.** No measured comparison of MobSF's flag rate against a manual read on a real app. That MobSF triages in minutes is the project's claim and our judgement.

## 4. References to read before working

- Apple Human Interface Guidelines: https://developer.apple.com/design/human-interface-guidelines
- Material 3: https://m3.material.io/
- Android app quality and core app quality checklist: https://developer.android.com/docs/quality-guidelines/core-app-quality
- Expo application services and release docs: https://docs.expo.dev/build/introduction/
- Play Console policy centre (the rules that reject builds): https://support.google.com/googleplay/android-developer/
- React Native performance: https://reactnative.dev/docs/performance

## 5. Checklist before delivering

1. Release build installed on a real device, cold start timed.
2. Keystore backed up, documented by location and owner, never in the repo.
3. Offline behaviour tested: airplane mode, slow network, resumed session.
4. Permissions requested in context; denial path handled.
5. Arabic RTL checked on device with real content.
6. Crash reporting wired and one crash forced to confirm it reports.
7. Store listing assets and privacy answers drafted.
8. Version and build number scheme written down.
9. iOS built, or explicitly stated as not built.

## 6. Where our own work has fallen short

- **pola-furniture-app:** jest 13/13 and a clean type check, Android debug and release build from the repo, and no
  device verification at all. iOS never built, store never attempted.
- **My-app- (CyberOS):** four open items before any release, and device verification is one of them; the emulator path
  with the current host was exhausted.
- **No Play account exists**, so neither app can ship. That is a one-line gap that has blocked the field for weeks.

