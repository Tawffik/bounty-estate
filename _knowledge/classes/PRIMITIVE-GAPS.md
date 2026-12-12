# Primitive gaps found while filing the 2026-12-09 attempts

Fifteen attempts filed on 2026-12-09 all cite **C37** ("A TLS certificate's wildcard SAN as an estate map") as their
primitive, and none of them reads a certificate. That is a statement about this library, not about the attempts: the
recon work in this lane reads what an application publishes about itself, and the library has one row for that whole
family. Each attempt now names the row it actually exercises, marks C37 as the nearest row rather than the row
exercised, and cites one of the gaps below.

A gap is not a licence to skip the primitive note: an attempt that cites a gap still has to say what it read, over what
transport, and what the response proved. The gap exists so the next attempt can be bound to a real row instead of to the
nearest one.

| Gap | Name | Mechanism the attempt actually uses | Attempts that need it (2026-12-09) | Why C37 does not cover it |
| --- | --- | --- | --- | --- |
| G1 | Published-schema inventory | Enumerate an API's own published schema set (Swagger/OpenAPI), namespace by namespace, to sort which namespaces answer without a session | ovhcloud `api-namespace-sort`, ovhcloud `soyoustart-api-sort` | No certificate involved. The map comes from the API's schema documents, and its unit is the operation, not the host |
| G2 | Build-manifest route inventory | Read the application's own JS build manifest (Next.js `_next/static/*/_buildManifest.js` and siblings) for the route list, and the hosts its chunks name | perlego `route-inventory`, hubstaff `anonymous-surface-pass` | The artifact is a bundle the app serves to every visitor, and it enumerates routes, which a SAN set never does |
| G3 | Sitemap namespace enumeration | Read the sitemap index and its children as the site's own statement of its public object namespaces (book ids, publisher ids, topic and subtopic ids, keyterms, locale prefixes) | perlego `book-id-space-and-reader-route`, `html-sitemaps`, `keyterm-passages`, `locale-consistency`, `publisher-surface`, `topic-subtopic-surface`; hubstaff `talent-public-map` | A sitemap is a deliberate publication of object ids; a SAN set is a side effect of certificate issuance, and the two leak different things |
| G4 | Named-host anonymous response boundary | One anonymous GET per in-scope host, compared host by host, to locate where the public surface ends and a session begins | cloudinary `first-anonymous-boundary` | The comparison is between responses, not between names; the certificate would name the same five hosts and say nothing about what each one answers |
| G5 | Login-flow redirect shape | Follow the login redirect each host issues and test whether the authorization endpoint it names constrains its redirect target | hubstaff `login-flow-shape` | This is a control on a redirect parameter, tested with two probes, not a host map |
| G6 | Public listing surface probe | Test a public listing surface for contact-data exposure and for an action route reachable without a session | hubstaff `talent-public-surface` | The unit is a listing and the question is what it exposes, not which hosts exist |
| G7 | Rendered-page request inventory | Read what a page requests when rendered in a browser as the application's own statement of its data flow | perlego `reader-preview-anonymous` | The evidence is the request set a rendered page emits, which no certificate records |
| G8 | Path-derived redirect on a canonicalising edge | Send a redirecting root a double-slash and an encoded-slash path, and read whether the Location is built from it | ovhcloud `redirect-shell-shape` | C7 is a return parameter on an SSO response; this is a path on an ordinary 301, and the answer is decided by how the edge normalises the request line |
| G9 | A credential in a request URL to a host the page did not intend | A credential placed in a request URL by a script, disclosed to every third party that receives it in the request line, with the token absent from every `Referer` | cloudinary `findings/C1-claim-token-leak.md` (2026-12-10) | C37 is a certificate row and does not apply; the nearest row is not C37 but the note in `_knowledge/classes/state/ANON-READ.md`, which says in terms that leaking data through request URLs is a side channel no class file reaches yet |
| G10 | A credential minted at provisioning is not rotated when the object changes owner | The API key and secret minted at provisioning still authenticate on the management API after the cloud is claimed, and an unsigned preset write and delete succeed | cloudinary `findings/C1-claim-token-leak.md` (2026-12-10) | C37 is a certificate row and does not apply; the nearest row is `ADMIN-1`, which describes an endpoint reachable without a session, while this route is called with the account's own key - a different mechanism |

## What this asks of the library

Three of the seven (G1, G2, G3) cover eleven of the fifteen attempts and are the same shape at different artifacts: a
document the application publishes, read for the object namespaces it enumerates. If the library takes one row from this
list, it should take that one, written so the artifact is a parameter.

The library took it: `C68` in `classes/PRIMITIVES.md`, added 2026-12-09, written so the artifact is a
parameter, with the perlego sitemap index captured as `S105` in `sources/SOURCES.md`. The eleven attempts that
cite G1, G2 or G3 should cite `C68`; G4 to G8 keep their gap id until a second attempt needs the shape.

The other four are single attempts each, and are recorded so that the next attempt of the same shape has a row to cite
rather than a nearest match. None of them is proposed as a class until a second attempt needs it.

## Counted debt, named here so it is not only a number a script prints

`scripts/knowledge-return.py` reports one attempt that cannot become a class-file row. It is recorded in this list
rather than left in the report, because a debt nobody can find is a number, and a debt written down is a known gap.

- **KR-01** `programmes/superdrug/attempts/2026-12-08-unmeasured-list-g5-g28-g24.md`, on `hybris-occ` row 14, "leak PII
  into logs and referrers through request URLs". The row quotes its public source and the source prints no request, so a
  class file built on it would carry a falsifier with nothing behind it. Owner: this lane. Closes when a lane measures
  `hybris-occ 14` on a live target, or a capture prints the request the row's source does not.
