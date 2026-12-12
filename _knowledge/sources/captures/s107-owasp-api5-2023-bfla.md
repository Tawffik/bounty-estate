fetched 2026-12-09 from https://owasp.org/API-Security/editions/2023/en/0xa5-broken-function-level-authorization/

OWASP API Security Top 10, 2023 edition, API5:2023 Broken Function Level Authorization. These are the four
sentences the function-level family is built on: the three questions the page says to ask of a role, and its
warning that a path does not say which kind of endpoint sits behind it. Copied from the fetched page without
editing; the page carries no publication date of its own, so the date on this capture is the fetch date.

```
Can a regular user access administrative endpoints?

Can a user perform sensitive actions (e.g. creation, modification, or deletion ) that they should not have access to by simply changing the HTTP method (e.g. from `GET` to `DELETE`)?

Can a user from group X access a function that should be exposed only to users from group Y, by simply guessing the endpoint URL and parameters (e.g. `/api/v1/users/export_all`)?

Don't assume that an API endpoint is regular or administrative only based on the URL path.
```
