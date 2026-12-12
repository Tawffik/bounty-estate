fetched 2026-12-09 from https://sitemap.perlego.com/sitemap_index.xml, named by https://www.perlego.com/robots.txt

Perlego's own robots.txt names five sitemap indexes, one per locale; the English one is the URL above. Both were
read today with one anonymous `GET` each, `curl` 8.x, user-agent
`Tawfik-security-research/1.0 (bug bounty; https://github.com/Tawffik)`, no redirect follow, no session, no
payload. robots.txt answered `200`, `text/plain; charset=UTF-8`, 4,040 bytes; the index answered `200`,
`text/xml`, 2,571 bytes.

The two requests, as sent:

```
GET https://www.perlego.com/robots.txt  200  text/plain; charset=UTF-8  4,040 bytes
GET https://sitemap.perlego.com/sitemap_index.xml  200  text/xml  2,571 bytes
```

The index's `<loc>` entries, verbatim and in the file's own order:

```
https://sitemap.perlego.com/sitemap-static.xml
https://sitemap.perlego.com/sitemap-topics-1.xml
https://sitemap.perlego.com/sitemap-subtopics-1.xml
https://sitemap.perlego.com/sitemap-index-keyterms-1.xml
https://sitemap.perlego.com/sitemap-publishers-1.xml
https://sitemap.perlego.com/sitemap-book-22.xml
https://sitemap.perlego.com/sitemap-book-21.xml
https://sitemap.perlego.com/sitemap-book-20.xml
https://sitemap.perlego.com/sitemap-book-19.xml
https://sitemap.perlego.com/sitemap-book-18.xml
https://sitemap.perlego.com/sitemap-book-17.xml
https://sitemap.perlego.com/sitemap-book-16.xml
https://sitemap.perlego.com/sitemap-book-15.xml
https://sitemap.perlego.com/sitemap-book-14.xml
https://sitemap.perlego.com/sitemap-book-13.xml
https://sitemap.perlego.com/sitemap-book-12.xml
https://sitemap.perlego.com/sitemap-book-11.xml
https://sitemap.perlego.com/sitemap-book-10.xml
https://sitemap.perlego.com/sitemap-book-9.xml
https://sitemap.perlego.com/sitemap-book-8.xml
https://sitemap.perlego.com/sitemap-book-7.xml
https://sitemap.perlego.com/sitemap-book-6.xml
https://sitemap.perlego.com/sitemap-book-5.xml
https://sitemap.perlego.com/sitemap-book-4.xml
https://sitemap.perlego.com/sitemap-book-3.xml
https://sitemap.perlego.com/sitemap-book-2.xml
https://sitemap.perlego.com/sitemap-book-1.xml
https://sitemap.perlego.com/sitemap-html-sitemap-1.xml
https://www.perlego.com/knowledge/sitemap.xml
```

The names are the application's own vocabulary for its own objects: `topics`, `subtopics`, `index-keyterms`,
`publishers`, `book-1` to `book-22`, `html-sitemap`, and a separate `knowledge` index on the `www` host. Nothing
here is a route or a request. It is an index of the names the application gives its objects, which is what the
`C68` row reads it for.

Two things this capture does not say. It does not say the child sitemaps are reachable, because none was
requested; and it does not say the names are complete, because an index enumerates what its generator was told
to enumerate. The row is written so that neither has to be true.
