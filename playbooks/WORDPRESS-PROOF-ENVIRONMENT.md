# WordPress proof environment (no root, no Docker, no MySQL server)

What this is for: proving a WordPress plugin or core finding against a real
WordPress with two accounts, when the box you have has no PHP, no database server
and no Docker. A static PHP binary plus the official SQLite drop-in is enough.
Verified end to end on 11 December 2026.

Where it lives: run everything under `/tmp/wp`. It survives a sandbox restart if
`/tmp` does, and it is throwaway by design.

---

## 1. PHP interpreter (8 MB, no install)

```
curl -sSL -o /tmp/php.tar.gz 'https://dl.static-php.dev/static-php-cli/common/php-8.3.14-cli-linux-x86_64.tar.gz'
mkdir -p /tmp/phpt && tar -xzf /tmp/php.tar.gz -C /tmp/phpt
/tmp/phpt/php -v
```

It carries what WordPress needs: `pdo_sqlite`, `sqlite3`, `mbstring`, `curl`,
`gd`, `zip`, `json`, `dom`, `fileinfo`, `openssl`, and `pdo_mysql` if you ever
want it.

## 2. WordPress and the SQLite drop-in

```
curl -sSL -o /tmp/wp.tar.gz https://wordpress.org/latest.zip
unzip -q /tmp/wp.tar.gz -d /tmp && mv /tmp/wordpress /tmp/wp/site
curl -sSL -o /tmp/sqlite.zip https://downloads.wordpress.org/plugin/sqlite-database-integration.latest-stable.zip
unzip -q /tmp/sqlite.zip -d /tmp/wp/site/wp-content/plugins/
cp /tmp/wp/site/wp-content/plugins/sqlite-database-integration/db.copy /tmp/wp/site/wp-content/db.php
```

## 3. wp-config.php — no database at all

The drop-in takes over when `DB_NAME` is set and `pdo_sqlite` is present.

```php
<?php
define('DB_NAME','wordpress'); define('DB_USER','wordpress');
define('DB_PASSWORD','wordpress'); define('DB_HOST','localhost');
define('DB_CHARSET','utf8'); define('DB_COLLATE','');
define('AUTH_KEY','a1');define('SECURE_AUTH_KEY','a2');define('LOGGED_IN_KEY','a3');define('NONCE_KEY','a4');
define('AUTH_SALT','b1');define('SECURE_AUTH_SALT','b2');define('LOGGED_IN_SALT','b3');define('NONCE_SALT','b4');
$table_prefix='wp_';
define('WP_HOME','http://127.0.0.1:8099');
define('WP_SITEURL','http://127.0.0.1:8099');
if(!defined('ABSPATH')) define('ABSPATH', __DIR__ . '/');
require_once ABSPATH . 'wp-settings.php';
```

## 4. Install

```
/tmp/phpt/php -r 'define("WP_INSTALLING",true);
$_SERVER["HTTP_HOST"]="127.0.0.1:8099"; $_SERVER["REQUEST_URI"]="/"; $_SERVER["REQUEST_METHOD"]="GET";
require "/tmp/wp/site/wp-load.php"; require_once ABSPATH."wp-admin/includes/upgrade.php";
$r=wp_install("site","admin","admin@example.test",true,"","password123");
echo "user_id=".$r["user_id"]."\n";'
```

A `sendmail: not found` line is normal and harmless.

## 5. Serve, and use it

```
/tmp/phpt/php -S 127.0.0.1:8099 -t /tmp/wp/site
```

Expected shapes: homepage 200 with ~80 KB, `/wp-json/` 200, a bare
`admin-ajax.php` request 200 or 400 (not a failure).

---

## Traps that cost real minutes

1. **The port in `WP_HOME` must match the port you serve on.** Otherwise every
   request 301s to the other port and curl follows it into a 404 that looks like a
   broken install.
2. **A background server dies the moment the bash call returns.** Start the
   server and run the whole test inside one call; do not end a call with `wait`
   while it runs, or the call times out at 45 seconds. Pattern:
   `(/tmp/phpt/php -S ... > /tmp/wp/server.log 2>&1 & echo $! > /tmp/wp/pid); sleep 2; ...tests...; kill $(cat /tmp/wp/pid)`
3. **A 301 on a `?p=<id>` URL** means the canonical redirect; add `-L`.
4. **Nonces are per-session.** A nonce printed to a logged-out visitor verifies
   only for logged-out requests. Log in first (cookie jar), then read the nonce
   from a page that session can load, or the check fails with `-1` / 400 and looks
   like a capability check.

## Two accounts, quickly

```
# Subscriber
/tmp/phpt/php -r '$_SERVER["HTTP_HOST"]="127.0.0.1:8099";require "/tmp/wp/site/wp-load.php";
$id=wp_insert_user(["user_login"=>"sub1","user_pass"=>"password123","user_email"=>"sub1@example.test","role"=>"subscriber"]);
echo $id."\n";'

# Log in with a cookie jar
curl -s -c /tmp/wp/cj.txt -o /dev/null 'http://127.0.0.1:8099/wp-login.php'
curl -s -b /tmp/wp/cj.txt -c /tmp/wp/cj.txt -L -o /dev/null \
  -d 'log=sub1&pwd=password123&wp-submit=Log+In&testcookie=1' 'http://127.0.0.1:8099/wp-login.php'
```

## Install and activate a plugin from a zip you already have

```
cp -r /tmp/ps/src/<slug>/<slug> /tmp/wp/site/wp-content/plugins/<slug>
/tmp/phpt/php -r '$_SERVER["HTTP_HOST"]="127.0.0.1:8099";require "/tmp/wp/site/wp-load.php";
require_once ABSPATH."wp-admin/includes/plugin.php";
$r=activate_plugin("<slug>/<main-file>.php"); echo is_wp_error($r)?$r->get_error_message():"ok";'
```

## Prove a handler properly

1. Two accounts: Administrator (ID 1) and Subscriber.
2. Build the object the Subscriber should not reach, as the Administrator
   (a menu item, a thread, a post, an option).
3. Log in as the Subscriber, load the page that carries the nonce, read it out of
   the HTML.
4. Send the exact request the plugin's own JS would send, with that nonce.
5. Record: request, response, and the database state before and after
   (`get_post_meta`, `get_option`, `$wpdb` read). Then check whether the change is
   visible on the public site.

A boolean response means the capability check is missing but nothing was obtained.
Content in the response, or a change visible to other users, is the finding.
