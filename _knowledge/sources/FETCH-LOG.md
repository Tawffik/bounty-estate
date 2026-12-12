# FETCH-LOG - the capture re-fetches of 2026-12-09

One row per capture the knowledge lane re-fetched on 2026-12-09, because a capture head that asserts a
fetch date has to be checkable. The time is EET, taken from the saved fetch output's own mtime, and the result is
what comparing that output with the stored capture body showed.

What this proves and what it does not: it proves which URL was fetched, when, and what the comparison
found. It does not hold the bytes that came back. A reader checks a row by re-fetching the URL and comparing with
the capture in `captures/`, not by reading a second copy here. Where the comparison found a difference, the row
names it, and where the difference was the page moving, the capture was left undated rather than re-dated.

| capture | url | fetched (EET) | result |
| --- | --- | --- | --- |
| `cve-2025-27434-cveorg.md` | https://www.cve.org/CVERecord?id=CVE-2025-27434 | 2026-12-09 03:57:07 | identical: the page text is the stored body, byte for byte |
| `cve-2022-41204.md` | https://www.cve.org/CVERecord?id=CVE-2022-41204 | 2026-12-09 03:57:45 | identical: the page text is the stored body, byte for byte |
| `cve-2023-37486-cveorg.md` | https://www.cve.org/CVERecord?id=CVE-2023-37486 | 2026-12-09 03:58:14 | appendix: page text unchanged; the capture also carries a CVE Services API quote appended on 2026-12-07 |
| `cve-2023-42481.md` | https://www.cve.org/CVERecord?id=CVE-2023-42481 | 2026-12-09 03:58:17 | identical: the page text is the stored body, byte for byte |
| `cve-2024-33003-cveorg.md` | https://www.cve.org/CVERecord?id=CVE-2024-33003 | 2026-12-09 03:58:20 | PAGE CHANGED, not re-dated: the record gained three affected versions (2105, 2011, 2205) in Product Status since the 2026-12-07 capture, so the page moved and the file keeps its old head |
| `cve-2024-39597-cveorg.md` | https://www.cve.org/CVERecord?id=CVE-2024-39597 | 2026-12-09 03:58:23 | identical: the page text is the stored body, byte for byte |
| `cve-2024-47577-cveorg.md` | https://www.cve.org/CVERecord?id=CVE-2024-47577 | 2026-12-09 03:58:26 | appendix: page text unchanged; the capture also carries a CVE Services API quote appended on 2026-12-07 |
| `cve-2025-12383.md` | https://www.cve.org/CVERecord?id=CVE-2025-12383 | 2026-12-09 03:58:30 | footer: page text unchanged apart from the site footer line |
| `cve-2025-24875.md` | https://www.cve.org/CVERecord?id=CVE-2025-24875 | 2026-12-09 03:58:33 | identical: the page text is the stored body, byte for byte |
| `cve-2026-24321-cveorg.md` | https://www.cve.org/CVERecord?id=CVE-2026-24321 | 2026-12-09 03:58:36 | footer: page text unchanged apart from the site footer line |
| `cve-2026-44761-cveorg.md` | https://www.cve.org/CVERecord?id=CVE-2026-44761 | 2026-12-09 03:58:39 | footer: page text unchanged apart from the site footer line |
| `cve-2026-58231-cveorg.md` | https://www.cve.org/CVERecord?id=CVE-2026-58231 | 2026-12-09 03:58:42 | footer: page text unchanged apart from the site footer line |
| `wp-check-ajax-referer.md` | https://developer.wordpress.org/reference/functions/check_ajax_referer/ | 2026-12-09 03:59:40 | identical: the page text is the stored body, byte for byte |
| `wp-current-user-can.md` | https://developer.wordpress.org/reference/functions/current_user_can/ | 2026-12-09 03:59:43 | PAGE CHANGED, not re-dated: the page was modified on 2026-12-08, where the signature changed from `$args` to `…$args` and a function row (wp_prefetch_admin_assets) was added, so the page moved and the file keeps its old head |
| `wp-maybe-unserialize.md` | https://developer.wordpress.org/reference/functions/maybe_unserialize/ | 2026-12-09 03:59:46 | identical: the page text is the stored body, byte for byte |
| `wp-options-api.md` | https://developer.wordpress.org/apis/options/ | 2026-12-09 03:59:49 | identical: the page text is the stored body, byte for byte |
| `wp-plugin-capabilities.md` | https://developer.wordpress.org/plugins/security/checking-user-capabilities/ | 2026-12-09 03:59:53 | identical: the page text is the stored body, byte for byte |
| `wp-register-setting.md` | https://developer.wordpress.org/reference/functions/register_setting/ | 2026-12-09 03:59:56 | identical: the page text is the stored body, byte for byte |
| `wp-sanitizing-data.md` | https://developer.wordpress.org/apis/security/sanitizing/ | 2026-12-09 03:59:59 | identical: the page text is the stored body, byte for byte |
| `wp-security-index.md` | https://developer.wordpress.org/apis/security/ | 2026-12-09 04:00:02 | identical: the page text is the stored body, byte for byte |
| `wp-verify-nonce.md` | https://developer.wordpress.org/reference/functions/wp_verify_nonce/ | 2026-12-09 04:00:05 | identical: the page text is the stored body, byte for byte |
| `go-filepath.md` | https://pkg.go.dev/path/filepath | 2026-12-09 04:00:09 | truncated: the stored body is the page's first 420 lines, unchanged |
| `go-html-template.md` | https://pkg.go.dev/html/template | 2026-12-09 04:00:12 | PAGE CHANGED, not re-dated: the page was republished on 2026-12-08 and its JavaScript section changed, so the page moved and the file keeps its old head |
| `go-math-rand.md` | https://pkg.go.dev/math/rand | 2026-12-09 04:00:15 | truncated: the stored body is the page's first 420 lines, unchanged |
| `mattermost-advanced-permissions.md` | https://docs.mattermost.com/administration-guide/onboard/advanced-permissions | 2026-12-09 04:00:18 | badges: page text unchanged apart from image and plan-badge lines the render now carries |
| `mattermost-plugin-access-control.md` | https://docs.mattermost.com/developers/integrate/plugins/components/server/access-control | 2026-12-09 04:00:21 | identical: the page text is the stored body, byte for byte |
| `mattermost-server-plugin-sdk.md` | https://docs.mattermost.com/developers/integrate/reference/server | 2026-12-09 04:00:26 | truncated: the stored body is the page's first 420 lines, unchanged |
| `mattermost-server-plugins.md` | https://developers.mattermost.com/integrate/plugins/server/ | 2026-12-09 04:00:30 | identical: the page text is the stored body, byte for byte |
| `php-type-juggling.md` | https://www.php.net/manual/en/language.types.type-juggling.php | 2026-12-09 04:00:33 | identical: the page text is the stored body, byte for byte |
| `php-unserialize.md` | https://www.php.net/manual/en/function.unserialize.php | 2026-12-09 04:00:36 | timestamp: page text unchanged apart from one comment's relative timestamp |
| `x10-ps-fragile-lock.md` | https://portswigger.net/research/the-fragile-lock | 2026-12-09 04:00:39 | excerpt: the stored body is a verbatim block of the page, unchanged |
| `x21-ps-blind-trust-csp.md` | https://portswigger.net/research/blind-trust-stealing-credentials-through-csp | 2026-12-09 04:00:43 | excerpt: the stored body is a verbatim block of the page, unchanged |
| `cve-2025-27435-opencve.md` | https://app.opencve.io/cve/CVE-2025-27435 | 2026-12-09 04:00:46 | identical: the page text is the stored body, byte for byte |
| `cve-2026-44761-breachbits.md` | https://breachbits.com/blog/cve-2026-44761-sap-commerce-cloud | 2026-12-09 04:00:49 | identical: the page text is the stored body, byte for byte |
| `onapsis-2026-0133.md` | https://onapsis.com/security-advisories/sap-hybris-sap-commerce-2205-on-premise-information-disclosure-through-apis/ | 2026-12-09 04:00:52 | identical: the page text is the stored body, byte for byte |
| `plugin-vuln-study-2026-11.md` | https://securesiteready.com/en/research/wordpress-plugins-2026-11 | 2026-12-09 04:00:55 | identical: the page text is the stored body, byte for byte |
| `secondtuesday-commerce.md` | https://secondtuesday.digitaldisciple.dev/component/sap-commerce-cloud | 2026-12-09 04:00:59 | identical: the page text is the stored body, byte for byte |
| `x31-referral-rhino.md` | https://rhinosecuritylabs.com/research/referral-beware-your-rewards-are-mine-part-1/ | 2026-12-09 04:01:02 | identical: the page text is the stored body, byte for byte |
| `x38-polkadot-xcm.md` | https://www.perimetersec.io/blog/polkadot-xcm-bounty | 2026-12-09 04:01:05 | identical: the page text is the stored body, byte for byte |
| `x8-bragjack.md` | https://forever.security/blog/bragjack-hijacking-5-browsers-via-built-in-ai-assistants/ | 2026-12-09 04:01:08 | assets: page text unchanged apart from the footer line and re-hashed image URLs |

## Captures not fetched, reason in the file's own head

| capture | why no fetch |
| --- | --- |
| `sap-kb-3246352.md` | the page sits behind a SAP for Me session |
| `sap-kb-3641255.md` | the page sits behind a SAP for Me session |
| `sap-kb-3780110.md` | the page sits behind a SAP for Me session |
| `h1-141090-starbucks.md` | a report page that may need a session is somebody's account |
| `my-healthhero-registration-shell.md` | target-side page; the register's rule is that no request went to a target host to produce it |
| `spartacus-pr-20279.md` | renders by script and is not the source; the pinned raw file is |
| `spartacus-asm-config.md` | the URL is pinned to commit c89f164a, so its bytes cannot change |

