fetched 2026-12-09 from https://relay.dev/graphql/objectidentification.htm

The Relay GraphQL object identification specification. Two sentences: the `Node` interface every conforming server
must expose, and the refetch rule that makes one global id enough to ask for any object of any type. That refetch
rule is why a global id is worth re-encoding: the specification requires the server to answer it. Copied from the
fetched page without editing; the page carries no publication date of its own, so the date on this capture is the
fetch date.

```
The server must provide an interface called `Node`. That interface must include exactly one field, called `id` that returns a non-null `ID`.

This `id` should be a globally unique identifier for this object, and given just this `id`, the server should be able to refetch the object.
```
