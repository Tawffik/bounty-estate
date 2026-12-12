---
name: cloud-storage
description: Use when an object-storage bucket name turns up - in a bundle, a DNS name, an error body, a certificate - and the question is whether the bucket lists, what the keys say about whose data it is, and whether the answer is a CDN or a leak.
triggers: [s3 bucket, bucket listing, list-type=2, gcs bucket, azure blob, digitalocean spaces, accessdenied, nosuchbucket, public read, cloud leak]
class: [axis gap: infrastructure, cloud and recon; CWE-732 nearest]
owner: AT-06 class knowledge
used-by: api, web-front
feeds: [playbooks/recon-js-and-params.md, playbooks/subdomain-takeover.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/api-contract-first.md]
---

# cloud-storage

## WHEN TO USE

- A hostname, a bundle string or an error body names a bucket: `<name>.s3.amazonaws.com`, `<name>.storage.googleapis.com`, `<name>.blob.core.windows.net`, a CDN origin in front of one.
- A programme's scope or policy mentions buckets, and says whether public ones are in scope.
- A page returns an XML error body rather than HTML, which is the provider's own voice rather than the application's.

## THE PRIMITIVE

Object storage has two permissions that are set separately and fail differently: reading an object you can name, and listing the bucket to learn the names. A bucket that is world-readable but not listable leaks only what someone else already published a link to. A bucket that lists is an index of everything in it, and the index is the finding before any object is opened.

The three answers are distinct and each one is a fact: a listing (200 with the provider's own result document), a refusal on the listing (403 `AccessDenied`, which proves the bucket exists and is not yours), and absence (404 `NoSuchBucket`, which proves only that the name is free). The artifact is the listing: key names, sizes, timestamps. One object's first bytes classify the content; nothing more is downloaded.

## THE REAL CASE

**"Cloud Leak: How A Verizon Partner Exposed Millions of Customer Accounts", UpGuard, 2017-07-11, discovery credited to Chris Vickery, UpGuard Director of Cyber Risk Research.** On 2017-06-08 Vickery found an Amazon S3 repository "fully downloadable and configured to allow public access": "The database and its many terabytes of contents could thus be accessed simply by entering the S3 URL." The bucket's subdomain was `verizon-sftp`, and its structure was month folders `Jan-2017` through `June-2017`, day folders inside them, and a couple of dozen compressed files per day, with logging stopping on June 22nd. The files were voice-recognition call logs from Verizon's customer support line, carrying customer names, addresses, phone numbers, satisfaction fields, and for a subset of records unmasked `PIN` codes and `CustCode` values, which are the identifiers Verizon used to verify callers. The bucket belonged not to Verizon but to NICE Systems, a third-party vendor; French-language files from Orange S.A., another NICE customer, were also present. UpGuard reported 14 million US customers from a sample, Verizon said 6 million. UpGuard notified Verizon on June 13th and the exposure was closed on June 22nd. Read at
https://www.upguard.com/labs/data-leaks/verizon-cloud-leak

Two things in that record are the skill's spine. The bucket name was a subdomain that named its owner, which is what made classification possible without downloading anything; and the exposure was a vendor's, holding the client's data, which is the shape that pays on this estate, where the platform is bought and hosted rather than built.

## THE TEST

1. Collect bucket names and record the source of each: bundle string, DNS name, error body, certificate, repository. A name with no recorded source is not a candidate.
2. Ask each name for its own listing, in the region host and the global host: `GET https://<bucket>.s3.amazonaws.com/?list-type=2` and the regional form. Record the status and the first line of the body verbatim.
3. Sort the three answers in the same minute: 200 with `ListBucketResult`, 403 `AccessDenied` with the bucket region header, 404 `NoSuchBucket`. A 403 with a region header is a real bucket that refuses, and it is the control for the 200.
4. If the bucket lists, read only the listing: key count on the first page, first and last key, extensions, date-partitioned prefixes. Do not paginate, do not download.
5. Open at most one object, and only its first bytes, to classify what the bucket holds. A manifest, a header line, or a JSON envelope is enough.
6. Classify the owner: does the bucket name, the prefix or the object name identify the organisation, or a vendor of it? A vendor's bucket holding the client's data is the finding, and the notification path runs through the client.
7. Stop: the listing, one object's first bytes, the owner classification, and the notification path. Nothing is downloaded, nothing is enumerated past the first page, and no personal record is opened.

**Artifact the attempt carries.** The bucket URL, the listing response's status and first lines with key names and sizes, and one object's first bytes with the classification they support.

**Stop condition.** One listing page and one object header per bucket; never a customer record, never a full download, never a second page of keys. A 403 is written as a 403 and the arm closes there.

## THE CONTROL

- **A bucket you own, private**, answers 403 `AccessDenied` on the listing and 200 on a signed URL. That is what "exists and is correct" looks like, and it is the reading a target's 403 must match.
- **A name that does not exist** answers 404 `NoSuchBucket`. Without both readings, a 403 cannot be told from a typo.
- **A 200 from the website endpoint** (`<bucket>.s3-website-<region>.amazonaws.com`) is an HTML index page, not a bucket listing. Two different services, one name.
- **A public CDN origin** serves assets the application references. The control question is whether the keys are the organisation's users' data or its published assets.

## FALSE POSITIVES

- **A deliberately public bucket.** Some programmes say so in their own words: Vinted's scope states that several of its buckets are public by design and are only findings when the contents clearly should not be. Read the programme's policy before the bucket.
- **A 403 read as "secure" or as "exposed".** It is neither; it is a refusal, and it closes the listing arm.
- **An `AccessDenied` from the wrong regional host**, where the provider redirects to the bucket's region and the redirect is read as a refusal.
- **A bucket of build artefacts, fixtures or public datasets**, with no personal data and no credentials.
- **A third party's bucket where the organisation's name appears only inside a filename** that a user uploaded.
- **A listing behind a CDN that caches a public index page**, which is a website, not object storage.

## WHAT IT PAYS

A listing that holds identity data, credentials or backups pays as a data-exposure report to the owner, and the vendor case above is the template: the bucket belonged to the vendor, the data to the client, and both had to be told. The estate's own measurement shows the more common outcome: on 2026-12-09 a `sililo.com` host returned 403 `application/xml` with `x-amz-bucket-region: eu-central-1`, recorded as "the correct posture, recorded as observed, no control is possible because we own no object in it" (`programmes/doctolib/TARGET-2026-12-09.md`). That is the honest reading of most bucket probes, and it belongs in the record as a closed arm rather than as a near miss.

## BENCHMARK

Accepted:

- The listing with key names, sizes and timestamps, and the classification that follows from them.
- The 403 and 404 readings that establish the bucket's existence and posture.
- The owner classification: whose bucket, whose data, and who must be told.
- One object's first bytes as content classification, with the byte count read.

Rejected:

- "The bucket is public", with no listing and no object.
- A 403 filed as exposure.
- A public-by-design asset bucket filed as a leak.
- A download of customer records to prove the leak.
- A bucket named in a bundle with no request made.

## SOURCES

- [S1] https://www.upguard.com/labs/data-leaks/verizon-cloud-leak - UpGuard, 2017-07-11, discovery credited to Chris Vickery: the `verizon-sftp` S3 bucket, fully downloadable by URL, month and day folders of call logs, unmasked PINs in a subset, Orange data alongside, the vendor-versus-client ownership, 14 million reported against Verizon's 6 million, and the 8 June to 22 June timeline. Steps 4 to 6 are this record's method with the download removed.
- [I] Estate: `programmes/doctolib/TARGET-2026-12-09.md` (the 403 `AccessDenied` with `x-amz-bucket-region`, recorded as correct posture with no control possible) and `programmes/vinted/scope.md` (public buckets by design, in scope only when the contents should not be). Measured 2026-12-10.
