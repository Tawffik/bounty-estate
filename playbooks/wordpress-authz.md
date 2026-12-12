---
name: wordpress-authz
description: Use when a target runs WordPress and a plugin route answers at admin-ajax.php or under /wp-json/ - authentication, a nonce and a capability are three different checks and a plugin usually has one of them.
triggers: [wordpress, wp-json, admin-ajax.php, wp_ajax_, register_rest_route, nonce, capability, plugin]
class: [axis gap: auth and authz; C62]
owner: AT-06 class knowledge
used-by: web-front
feeds: [playbooks/idor-object-level.md, _shared/EVIDENCE-STANDARD.md, playbooks/edge-vs-app.md, playbooks/CASE-LEDGER.md]
fed_by: [_knowledge/wordpress/PRIMITIVES.md rows 43-48, 53]
---

# wordpress-authz

**The class-axis row nearest this file is `C62` (function-level authorization on an admin surface). The WordPress family
has no `C` row of its own; it lives in `_knowledge/wordpress/PRIMITIVES.md` rows 43-48 and 53. That is a gap in the axis
and it is named here rather than papered over with a nearest row.**

## WHEN TO USE

- The host answers `/wp-json/`, `/wp-login.php`, `/wp-includes/`, or `X-Powered-By` naming WordPress, or a plugin
  directory under `/wp-content/plugins/` is readable.
- A plugin's JavaScript calls `admin-ajax.php?action=<name>`, or a `/wp-json/<namespace>/<version>/<route>` answers.
- A low-privilege account is obtainable: registration open, or an account you already hold at subscriber level.
- The estate's own row set is live: `_knowledge/wordpress/PRIMITIVES.md` rows 43 (an AJAX action with no capability
  check), 44 (a nonce used as the authorization decision), 45 (a REST route whose permission callback is missing or
  `__return_true`), 46 (logged-in checked, capability not), 47 (`is_admin()` read as a role check), 48 (options and meta
  written from caller input).

## THE PRIMITIVE

WordPress has three separate mechanisms and a plugin that uses one is often mistaken for a plugin that uses all three.
**Authentication** answers "is there a user". **A nonce** answers "did this request come from a page this site rendered",
which is CSRF protection: `check_ajax_referer` and `wp_verify_nonce` do not answer who may do the thing [S2][S4]. **A
capability check** (`current_user_can`) is the only one that answers "may this principal do this", and it is the one that
is usually missing [S1].

The structural reason is that hooks and routes run their callback by default. `add_action('wp_ajax_...')` fires for any
logged-in user; `register_rest_route` registers the route whether or not a `permission_callback` was supplied - since 5.5
a missing callback raises a `_doing_it_wrong()` notice, and the notice goes to the debug log while the route keeps
answering [S3]. A `permission_callback` of `__return_true` is the same thing, written on purpose.

So the question is never "does the plugin check something". It is which of the three it checks, and whether the write it
performs reaches state that belongs to the site or to another user rather than to the caller.

## THE REAL CASE

**CVE-2025-13317, Appointment Booking Calendar (codepeople) up to and including 1.3.96, CWE-862, CVSS 5.3**: the plugin
exposes an unauthenticated booking processing endpoint, `cpabc_appointments_check_IPN_verification`, that trusts
attacker-supplied payment notifications "without verifying their origin, authenticity, or requiring proper authorization
checks", so an unauthenticated attacker can arbitrarily confirm bookings and insert them into the live calendar through the
`cpabc_ipncheck` parameter, triggering administrative and customer notification mail. Finder: Md. Moniruzzaman Prodhan;
disclosed by Wordfence with the trac line references. Read at
https://cveawg.mitre.org/api/cve/CVE-2025-13317

The case is in this file because it is the shape a lane meets on this estate: a booking plugin, a public handler, no
capability check, and an effect that is visible to an administrator. It also shows why the class is not scored by the CVSS
alone: 5.3 for a confirmed booking, but the same missing check on a handler that writes an option is site takeover.

## THE TEST

1. Enumerate what the site publishes about itself:
   `curl -sS https://HOST/wp-json/ | jq -r '.namespaces[]'` and then, per namespace,
   `curl -sS https://HOST/wp-json/<ns>/<v> | jq -r '.routes|keys[]'`.
2. Harvest the action names from the plugin's own JavaScript, not from a wordlist:
   `curl -sS "https://HOST/wp-content/plugins/<slug>/js/app.js" | grep -oE "action['\"]?\s*[:=]\s*['\"][a-z0-9_]+" | sort -u`
   and the same for any inline script the page enqueues.
3. Anonymous arm, per route and per action, with the parameters the plugin's own JavaScript sends:
   `curl -sS -o /dev/null -w '%{http_code} %{size_download}\n' -X POST https://HOST/wp-admin/admin-ajax.php -d 'action=<name>&<params>'`
   Record the body too: WordPress answers HTTP 200 with `{"success":false}` or `0`, so the status code alone is not an answer.
4. Subscriber arm. Sign in as the low-privilege account, read that account's own REST nonce (the `X-WP-Nonce` the site
   hands the browser, or `admin-ajax.php?action=rest-nonce`), then repeat step 3 with `X-WP-Nonce: <nonce>` and with the
   `_wpnonce` the plugin's page carries. A nonce is per-user and per-action, so the low-privilege account can mint its own.
5. Read the effect back, not the reply: fetch the option, post, meta, transient or user record the handler was supposed to
   change, before and after, from a second route. A write with no readable effect is unmeasured, not a finding.
6. The control that matters: run the identical request as an administrator. If the administrator's write produces the same
   state change and the subscriber's does not, the route does the thing and the check works. If both produce it, the check
   is missing.
7. Isolate the nonce: repeat the subscriber arm with a random nonce and with no nonce. `-1` or a 403 proves the nonce check
   exists; it proves nothing about the capability check.
8. Classify the write before ranking it: site-wide state (an option, `users_can_register`, `default_role`, a plugin
   setting) is takeover-shaped; another user's data is a disclosure or a takeover of that account; the caller's own meta is
   not a finding.

**Artifact the attempt carries.** The route or action and where it came from (the plugin's own JavaScript or the REST
index), the unauthenticated and low-privilege requests with their bodies, the administrator's identical request, and the
state read back before and after from a second route.

**Stop condition.** One write, on a site you are authorised to test, with the state read back and reverted. No write that
a customer or an administrator will see, no option that changes who may register, and no second write to prove the first
one was not a fluke.

## THE CONTROL

What a positive answer looks like through the sanctioned path:

- **The administrator succeeds and the subscriber does not**, on the same route, in the same minute, with the state read
  back after each. That pair is the finding.
- **The route is real.** The administrator's request produces the state change the handler is for, so the route is not a
  stub and the effect is not imagined.
- **The refusal is the application's.** A `{"success":false}`, a `-1`, or a `rest_forbidden` code from WordPress itself. An
  edge 403 or a site-wide auth redirect is not a control; run `playbooks/edge-vs-app.md`.
- **The nonce is obtainable by the low-privilege account.** If the nonce is only enqueued on admin screens, the write is
  not reachable by a subscriber and there is no finding to file, only a note.

## FALSE POSITIVES

- **A nonce failure read as a capability check.** `-1` means the nonce was wrong. It says nothing about who may write.
- **`{"success":false}` at HTTP 200 read as a refusal of the request.** Read the body and the state.
- **A `wp_ajax_nopriv_` handler.** Public handlers are the design for logged-out flows (contact forms, search
  suggestions). The question is what they write, not that they answer.
- **A subscriber writing only its own user meta or its own profile.** That is the feature.
- **A write into a transient or option nothing reads.** Measure the effect before ranking it.
- **`wp/v2/users` listing authors.** That is core behaviour, not a plugin gap.
- **A route that requires a capability the subscriber happens to have** (for example `read`). Check which capability the
  handler names, not whether a check exists.
- **Multisite.** `is_super_admin()` and per-site roles are different checks; a site admin is not a super admin.
- **An edge cache replaying an administrator's response** to your session. Vary the nonce and see whether the body changes.

## WHAT IT PAYS

Site takeover when the write reaches an option that decides who may register or what role they get; stored XSS to an
administrator when the write reaches content that is rendered in the admin; customer PII when the plugin is a shop or
booking plugin and the write reaches orders or bookings. On this estate the pharmacy host carries prescription-adjacent
data, so a read of another customer's record ranks above a defacement.

## BENCHMARK

Accepted:

- The route or action, where it was found, and the three arms: anonymous, low privilege, administrator.
- The effect read back from a second route, before and after, with the revert stated.
- Which of the three checks the handler makes: authentication, nonce, capability, and the evidence for each.
- The administrator's request producing the same effect, which proves the route does the thing.
- The capability the handler names, where one exists.

Rejected:

- A `-1` or a `rest_forbidden` read as a capability finding.
- A `{"success":false}` at HTTP 200 read as a refusal of the request rather than of the nonce.
- A subscriber writing its own user meta, filed as broken access control.
- A write into a transient or option nothing reads.
- A finding on a route the low-privilege account cannot reach without an administrator's nonce.

## SOURCES

- [S1] https://patchstack.com/academy/wordpress/vulnerabilities/broken-access-control/ - Patchstack Academy, Broken Access
  Control: processes on hooks and functions carry no permission or nonce check by default, so the developer must call
  `current_user_can` and verify a nonce with `wp_verify_nonce`, `check_admin_referer` or `check_ajax_referer`. The three
  mechanisms, separated.
- [S2] https://developer.wordpress.org/reference/functions/check_ajax_referer/ - WordPress developer reference,
  `check_ajax_referer`: verifies the Ajax request to prevent processing requests external to the blog. A CSRF check, and
  the citation for "a nonce is not authorization".
- [S3] https://developer.wordpress.org/reference/functions/register_rest_route/ - WordPress developer reference,
  `register_rest_route`: since 5.5.0 a missing `permission_callback` raises a `_doing_it_wrong()` notice, and the notice is
  the only consequence - the route still registers and still answers. The mechanism behind the missing-callback family.
- [S4] https://noroxi.com/en/blog/wps-hide-login-missing-authorization - Noroxi, "WPS Hide Login: Missing Authorization in
  an AJAX Handler" (2026-10-13): an authenticated AJAX handler in a plugin with 2,000,000+ installs validates a CSRF nonce
  but never checks the caller's capability, letting any logged-in subscriber overwrite site transients. The exact shape
  this file tests, in a current plugin.
- [S5] https://patchstack.com/articles/patchstack-weekly-week-19-secure-ajax-endpoints/ - Patchstack Weekly week 19, Robert
  Rowley, on securing AJAX endpoints: the authenticated-or-not question and the nonce question are answered separately.
  Why step 3 and step 4 are two arms and not one.
- [I] Estate surface: `onlinepharmacy.superdrug.com` is recorded as WordPress with its REST answering 401
  (`programmes/superdrug/plan/02-target-map.md`), and the twelve WordPress rows are
  `_knowledge/wordpress/PRIMITIVES.md` rows 43-48 and 49-54.
