fetched 2026-12-07 by the stack library lane, public source, no request to a target host (recorded in `_knowledge/sources/SOURCES.md`, X27)

committed 2026-12-07 (fetch time not recorded; the date is the file's first commit)

[1] Payment Method Validation Bypass via Order Update Flow | Free Bug Bounty Writeup | LogicalBreach Academy — academy.logicalbreach.com (2026-05-30)
https://academy.logicalbreach.com/writeups/payment-method-validation-bypass-via-order-update-flow-0f9955f9

# Payment Method Validation Bypass via Order Update Flow

gpk21 May 30, 2026

> Writeup — Business Logic Vulnerability

## Summary

A grocery-delivery platform's GraphQL API trusted a client-supplied `paymentMethod` value during the order update flow without re-validating authorization for that method. By starting an order with a card that was guaranteed to decline, letting it drop into a `PENDING` state, and then intercepting the "fix payment" request to swap `CARD → INVOICE`, an authenticated low-privilege user could push the order to `CONFIRMED` and into fulfillment without any payment ever being processed.

- Class: Business Logic Error — Insufficient Payment-Method Validation

### Identification Required

You must be logged in to read this writeup. Join our community of researchers today.

### Discussion

No comments yet.

Be the first to share your thoughts
