# Idea: permission-model-does-not-cover-the-surface

3 entries: WEB-11, WEB-12, WEB-13.

## What the idea is

The permission model was written for the surface that existed when it was designed, and a later surface - an undocumented operation, a new API generation, a new field added by a framework - resolves the same objects without it.

## The entries

| Id | Target | Surface | Precondition | What it adds to the idea |
| --- | --- | --- | --- | --- |
| `WEB-11` | Shopify | graphql | two-accounts | An internal mutation shipped without the permission check that the documented path enforced, because the permission model was applied to the UI's routes and not to the API surface. |
| `WEB-12` | HackerOne | graphql | one-account | A framework upgrade added a second accessor to every collection, and the authorization work had been done on the first one. |
| `WEB-13` | GitHub | graphql | one-account | A newer API surface resolved permissions from the app installation rather than from the token's granted scopes. |

## What varies, and what that tells you

**What varies.** Why the surface was outside the model: an undocumented mutation shipped without the UI's check (WEB-11), a second API generation that resolved scopes from the installation (WEB-13), a framework upgrade that added a new accessor to every collection (WEB-12).

**What that tells you.** Two of the three were introduced by an addition, not by a mistake in the existing code, so the useful test is to enumerate the surface rather than to read the check: list the operations the JS bundle calls, list the API generations, list the fields a serializer exposes, and compare each against the model. A target that has recently migrated or added a product line is the best candidate.

