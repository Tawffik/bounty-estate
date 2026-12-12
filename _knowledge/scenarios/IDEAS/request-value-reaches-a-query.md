# Idea: request-value-reaches-a-query

3 entries: INJ-01, INJ-02, CVE-2023-34362.

## What the idea is

A value the caller controls is concatenated into a query instead of bound to it. The interesting part is never that SQL injection exists; it is which field the developers did not think of as input, and which layer between the caller and the query was assumed to be filtering.

## The entries

| Id | Target | Surface | Precondition | What it adds to the idea |
| --- | --- | --- | --- | --- |
| `INJ-01` | data.gov | http-header | nothing | The value was a `User-Agent` captured for logging, so the field was never classified as input by the people who wrote the query. |
| `INJ-02` | Valve | query-parameter | one-account | The payload was split across an array parameter, so the WAF matched the pieces and the query received the joined string. |
| `CVE-2023-34362` | MOVEit Transfer | appliance | nothing | The unauthenticated public surface of an appliance that sits next to the data, so one injection was both a database read and a foothold on the host. |

## What varies, and what that tells you

**What varies.** Which field carries the value (a header, an array parameter, an appliance's public form), what sits between the caller and the query, and what the injection buys (time-based confirmation, a data read, a web shell).

**What that tells you.** In all three the assumed defence was somewhere other than the query: a WAF, a logging path nobody reviewed, a vendor's own appliance code. So the question to ask on a target is not "is there SQL injection here" but "which of my inputs reaches a query through a path that no one treats as input", and the headers and array-shaped parameters are where that path is usually unguarded.
