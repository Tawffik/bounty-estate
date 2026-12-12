fetched 2026-12-07 by the stack library lane, public source, no request to a target host (recorded in `_knowledge/sources/SOURCES.md`, X29)

committed 2026-12-07 (fetch time not recorded; the date is the file's first commit)

[1] One Email, Multiple Accounts: Account Duplication | bugbounty.wiki — bugbounty.wiki (2026-06-25)
https://bugbounty.wiki/r/writeups-one-email-multiple-accounts-account-duplication

One Email, Multiple Accounts: Account Duplication | bugbounty.wiki

# One Email, Multiple Accounts: Account Duplication

The registration flow failed to normalise the email address before checking for duplicates, so an attacker could create multiple accounts using the same email by adding a plus sign prefix. This allowed unlimited account creation tied to one inbox.

 SM ![](https://bugbounty.wiki/logos/scriptjacker.medium.com.webp) Published on scriptjacker.medium.com · 25 Jun 2026 

The original lives on scriptjacker.medium.com

We do not hold its text, so we link to it rather than copy it. The other two tabs are our own rewrites, checked against it.

 The longer AI write-up has not been written yet; the short version is below. 

1. Writing the technical write-up
2. Writing the version for beginners
3. Checking every passage against the original
4. A second AI model reviewing it for accuracy and clarity

## How it worked

### Root cause

Likely the server compared the raw, unnormalised email string against existing records without trimming or canonicalising it first.

### Impact

An attacker could create unlimited accounts tied to the same email inbox, potentially abusing free trials or other account-based limits.

### What the attacker needed

A registered email address; ability to intercept and modify requests

### The fix

The server should trim, sanitise, and normalise the email address before checking for duplicates.

## How it was found

1. Open the registration page and enter an already registered email.
2. Observe the front-end error saying the email has already been taken.
3. Intercept the registration request in a proxy tool.
4. Modify the email parameter by adding a plus sign before the address.
5. Forward the request and observe a redirect to the new site page with a logged-in cookie.

Explained by bugbounty.wiki with AI from the original and checked against quotes from it; it can still be wrong. Read the original before relying on a detail.

 The longer AI write-up has not been written yet; the short version is below. 

1. Writing the technical write-up
2. Writing the version for beginners
3. Checking every passage against the original
4. A second AI model reviewing it for accuracy and clarity

When you sign up, the website checks if your email is already used. Here, the check was done on the exact text you typed, so adding a plus sign at the start made it look like a new email even though it still goes to the same inbox. This let the attacker make many accounts with one email.

## What is Business logic?

The application works as coded but not as intended: a negative price, a skipped payment step, a limit that can be crossed.

Spotted a mistake, or want this page removed? Request a correction or removal.

## Key facts

Platform

scriptjacker.medium.com

Bug class

Business logic flaws

Asset type

Web

Published

Write-ups

## scriptjacker

13 disclosed reports

## Business logic flaws
