fetched 2026-12-07 by the stack library lane, public source, no request to a target host (recorded in `_knowledge/sources/SOURCES.md`, X28)

committed 2026-12-07 (fetch time not recorded; the date is the file's first commit)

[1] Subscription Enforcement Bypass Leading to Unauthorized Full Appl — bugbounty.wiki (2026-07-02)
https://bugbounty.wiki/r/writeups-subscription-enforcement-bypass-leading-to-unauthorized-full-appl

Subscription Enforcement Bypass Leading to Unauthorized Full Appl

# Subscription Enforcement Bypass Leading to Unauthorized Full Appl

An expired subscription account could still access premium features after repeatedly clicking the restricted functionality. The application eventually granted access despite the account having no active subscription.

 MC ![](https://bugbounty.wiki/logos/medium.com.webp) Published on medium.com · 2 Jul 2026 

> The target application uses a subscription-based model where users must have an active trial or paid plan to access the app.
> 
> 0xMo7areb 🥷, on medium.com

The full write-up lives on medium.com

It belongs to its author, so we link to it rather than copy it. The other two tabs are our own rewrites, checked against it.

 The longer AI write-up has not been written yet; the short version is below. 

## How it worked

### Root cause

Likely the subscription check was only applied on the first attempt or was not enforced on every request, so repeated interactions bypassed it.

### Impact

Users with expired subscriptions could continue accessing features that should only be available to paying customers.

### What the attacker needed

An account with an expired subscription

## How it was found

1. Log in with an account that has an expired trial or subscription.
2. Try to use a premium feature and see the expiry message.
3. Keep clicking or interacting with the restricted feature multiple times.
4. See that access is eventually granted despite the expired subscription.
5. Repeat on other premium features and see the same bypass.

Explained by bugbounty.wiki with AI from the original and checked against quotes from it; it can still be wrong. Read the original before relying on a detail.

 The longer AI write-up has not been written yet; the short version is below. 

1. Writing the technical write-up
2. Writing the version for beginners
3. Checking every passage against the original
4. A second AI model reviewing it for accuracy and clarity

A subscription check is supposed to stop people using paid features once their plan ends. Here, the check was not applied every time, so clicking again and again eventually let the expired user in. This is a business logic flaw: the app's rules were not enforced consistently.

## What is Business logic?

The application works as coded but not as intended: a negative price, a skipped payment step, a limit that can be crossed.

Spotted a mistake, or want this page removed? Request a correction or removal.

## Key facts

Platform

medium.com

Bug class

Business logic flaws

Asset type

Web

Published

Source

9 disclosed reports
