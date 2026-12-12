fetched 2026-12-09 from https://owasp.org/API-Security/editions/2023/en/0xa1-broken-object-level-authorization/

OWASP API Security Top 10, 2023 edition, API1:2023 Broken Object Level Authorization. The sentences below are the
page's own account of where an object id lives in a request, of the listing endpoint that hands out the ids to walk,
of the line between an object-level and a function-level case, of the record rule the object-graph family varies
against, and of why an unpredictable id is a mitigation rather than the control. Copied from the fetched page
without editing; the page carries no publication date of its own, so the date on this capture is the fetch date.

```
Object IDs can be anything from sequential integers, UUIDs, or generic strings. Regardless of the data type, they are easy to identify in the request target (path or query string parameters), request headers, or even as part of the request payload.

Using another API endpoint, the attacker can get the list of all hosted shop names.

If an attacker manages to access an API endpoint/function they should not have access to - this is a case of Broken Function Level Authorization (BFLA) rather than BOLA.

Use the authorization mechanism to check if the logged-in user has access to perform the requested action on the record in every function that uses an input from the client to access a record in the database.

Prefer the use of random and unpredictable values as GUIDs for records' IDs.
```
