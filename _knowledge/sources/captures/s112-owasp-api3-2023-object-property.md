fetched 2026-12-09 from https://owasp.org/API-Security/editions/2023/en/0xa3-broken-object-property-level-authorization/

OWASP API Security Top 10, 2023 edition, API3:2023 Broken Object Property Level Authorization, which absorbed the
2019 mass-assignment category. Three sentences: the endpoint-side description of a property a caller may not change,
the page's advice against automatic binding, and its statement that fuzzing finds the hidden properties while the
response - or side-effect analysis when the property is not returned - is what says whether they can be changed.
Copied from the fetched page without editing; the page carries no publication date of its own, so the date on this
capture is the fetch date.

```
The API endpoint allows a user to change, add/or delete the value of a sensitive object's property which the user should not be able to access

If possible, avoid using functions that automatically bind a client's input into code variables, internal objects, or object properties

Fuzzing is usually used to identify additional (hidden) properties. Whether they can be changed is a matter of crafting an API request and analyzing the response. Side-effect analysis may be required if the target property is not returned in the API response.
```
