# DUPECHECK - mvdp-unauth-order-write

Converted to block form on 2026-12-11. The blocks dated 2026-12-05 are copied from the original prose check of the same candidate; nothing there was re-searched. Blocks dated 2026-12-11 are the pass run on that date.

## Record

```
searched: WPScan plugin page for wc-vendors, looking for anything on the legacy dashboard shipment handlers
where: wpscan.com plugin page for wc-vendors
when: 2026-12-05
returned: nothing for 2.7.2.1, 2.7.3 or 2.7.4 and nothing on shipment handlers; the page has not been refreshed since August 2026, so its silence carries little weight.
```
```
searched: Patchstack database for the plugin, full vulnerability history newest first
where: patchstack.com/database/wordpress/plugin/wc-vendors/
when: 2026-12-05
returned: 0 present, 13 patched, 3 mitigation rules; newest three dated 2026-12-03 (XSS, Broken Access Control, LFI), all fixed in 2.7.4.
```
```
searched: Patchstack advisory page for the 2.7.4 Broken Access Control
where: patchstack.com advisory wordpress-wc-vendors-marketplace-plugin-2-7-4-broken-access-control-vulnerability
when: 2026-12-05
returned: vulnerable before 2.7.4, patched 2.7.4, published 3 Dec 2026, CVSS 4.3, required privilege Vendor, CVE-2026-138501, reporter Yukou Tashiro, reported 18 Nov 2026; the text describes the class only and names no handler, route or component.
```
```
searched: CVE records for the plugin, by CVE id
where: cveawg.mitre.org
when: 2026-12-05
returned: six records: 138501 missing authorization before 2.7.4; 138502 PHP LFI; 138503 stored XSS; 81426 CSRF on front-end shipment status actions before 2.7.2.1; 81427 no ownership check on a front-end shipment status change before 2.7.2.1; 81428 custom-role IDOR before 2.7.2.1.
```
```
searched: NVD keyword search wc-vendors
where: services.nvd.nist.gov CVE API
when: 2026-12-05
returned: totalResults 4, which are the three 1385xx records with one counted twice; NVD holds no separate record for the September CVEs, so it cannot bound this plugin's history.
```
```
searched: Wordfence Threat Intel search for the plugin
where: wordfence.com/threat-intel/vulnerabilities/search?search=wc-vendors
when: 2026-12-05
returned: 9 advisories, including CVE-2026-81428 (authenticated custom-role IDOR, CVSS 4.3, affected before 2.7.2.1, published 2 Sep 2026, credited to Usama Arshad).
```
```
searched: GitHub advisory database query for the plugin
where: github.com/advisories?query=wc-vendors
when: 2026-12-05
returned: 15 advisories; the three newest are 138501, 138502 and 138503, published to GitHub on 2026-12-05; none of the 15 describes the legacy dashboard shipment handlers.
```
```
searched: wordpress.org changelog, every version from 2.7.2 to 2.7.4, for security-relevant lines
where: plugins.svn.wordpress.org/wc-vendors/trunk/readme.txt
when: 2026-12-05
returned: 2.7.2.1 hardened vendor product, vendor order action and vendor order permissions (Usama Arshad, Bhaveshkumar Parmar); 2.7.3 has no Security Fix line; 2.7.4 credits Yukou Tashiro for template loading and commission rate and KAIS0ps for product term input, plus a bug-fix line advertising security hardening for shipment tracking.
```
```
searched: code lineage of the legacy dashboard handler across the shipped tags, by hash
where: plugins.svn.wordpress.org/wc-vendors/tags/<version>/classes/front/dashboard/class-vendor-dashboard-legacy.php
when: 2026-12-05
returned: the file is byte-identical in 2.7.2, 2.7.2.1, 2.7.2.2 and 2.7.3, and 2.7.4 changes only four unrelated hunks; the shipment handler region (lines 84-167) is byte-identical in every release from 2.7.2 to 2.7.4. The 2.7.4 shipment-tracking hardening is in the new order controller, a different code path.
```
```
searched: public issues and forum threads for a cross-vendor tracking write
where: wordpress.org support forum and the project's issue surfaces
when: 2026-12-05
returned: forum threads are configuration questions about the tracking field, not reports of a cross-vendor write; there is no official public repository with an issue tracker, so a private report could exist unseen.
```
```
searched: this estate's own record for the same handler
where: the candidate folder and _shared/findings-ledger.jsonl
when: 2026-12-05
returned: no other programme folder in the repo claims this handler; the ledger carries three lines for the candidate and is stale against the folders.
```
```
searched: Patchstack database re-read, looking for anything published after the 2026-12-05 screen
where: patchstack.com/database/wordpress/plugin/wc-vendors/
when: 2026-12-11
returned: history now reads 0 present, 16 patched, and three advisories dated 7 Dec 2026 for versions before 2.7.4.1: PHP Object Injection, Cross Site Scripting, and Broken Access Control.
```
```
searched: the 2.7.4.1 Broken Access Control advisory in full, to see whether it names this handler
where: patchstack.com advisory wordpress-wc-vendors-marketplace-plugin-2-7-4-1-broken-access-control-vulnerability
when: 2026-12-11
returned: vulnerable before 2.7.4.1, patched 2.7.4.1, published 7 Dec 2026, CVSS 4.3, required privilege Vendor, CVE-2026-144082, reporter Rio Rizki Giofani, reported 1 Dec 2026, early warning 7 Dec 2026; like the earlier one it describes the class only and names no handler or route.
```
```
searched: the shipped 2.7.4.1 code for the legacy dashboard shipment handler, compared against 2.7.4
where: plugins.svn.wordpress.org/wc-vendors/tags/2.7.4.1 and /tags/2.7.4/classes/front/dashboard/class-vendor-dashboard-legacy.php
when: 2026-12-11
returned: the two bodies are identical (md5 8251417f53dd8923569ca2e15cf66b46 on both, same length); the update_tracking branch in 2.7.4.1 still verifies only the track-shipment nonce, then takes order_id and product_id from the request and writes item tracking meta, _wcv_tracking_details for the caller and the vendor-shipped flag with no ownership check. The 2.7.4.1 fix therefore did not touch this path, and the candidate is still live in the newest tag.
```

## Verdict

Verdict: clear. Not covered and not fixed. Two unnamed-component Broken Access Control advisories now sit in the same window at the same required privilege (Vendor): CVE-2026-138501, published 3 Dec 2026 and fixed in 2.7.4, and CVE-2026-144082, published 7 Dec 2026 and fixed in 2.7.4.1, two days after the original screen. Neither names a component, but the 2.7.4.1 tag shows the legacy dashboard handler byte-identical to 2.7.4, so the second fix did not reach this path either and the candidate is still live in the newest release.

**What this changes.** Duplicate risk is higher than the original check recorded: a triager who searches the class will find two Vendor-privilege access-control advisories on this plugin inside the same three weeks. The report must therefore lead with the handler and cite the 2.7.4.1 file, and it still cannot close the one gap the original named, which is the component inside CVE-2026-138501 and now inside CVE-2026-144082; only the owner can read those reports, from a Patchstack account.
