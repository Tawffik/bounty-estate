# Idea: verification-completes-without-the-secret

3 entries: WEB-10, AUTH-06, AUTH-07.

## What the idea is

A step that is supposed to prove the caller holds something (a code, a phone, an address) can be completed without it, because the field is optional, the type can change, or the proof is not bound to the object it is used for.

## The entries

| Id | Target | Surface | Precondition | What it adds to the idea |
| --- | --- | --- | --- | --- |
| `WEB-10` | Zomato | otp-flow | two-accounts | The OTP proved control of the phone number in the request, and the resource id travelled separately, so the code was never bound to the thing being claimed. |
| `AUTH-06` | hover.com | otp-flow | nothing | A missing field is not the same as a wrong one, and the check only handled the wrong case. |
| `AUTH-07` | GitLab | password-reset | nothing | The same parameter accepted a different type, and the code that built the mail used the value without checking its shape. |

## What varies, and what that tells you

**What varies.** The shape of the gap: an optional field that is skipped when absent (AUTH-06), a field whose type can change so the comparison behaves differently (AUTH-07), and a code issued against one object and verified against another (WEB-10).

**What that tells you.** The first two are one request each and are worth trying on every verification endpoint; the third needs a second account and a target where the code and the object are separate parameters. In all three the check was implemented for the happy path, and the state that proves control was never bound to the thing being controlled.

