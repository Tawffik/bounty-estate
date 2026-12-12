# Sink map: source to sink, per language

One map. `rules/` encodes it for semgrep; the Joern queries in `queries/` walk the same names
over a CPG. A class only enters this map when a programme we work has the source in hand:
PHP for WordPress-family code (see the rule-55 note in README), Java for the servlet-shaped
targets, JavaScript for Mattermost's webapp and every SPA, Go for Mattermost's server.

## Source models

| Language | Source | Where it enters |
| --- | --- | --- |
| PHP | `$_GET`, `$_POST`, `$_REQUEST`, `$_COOKIE`, `$_SERVER['HTTP_*']`, `php://input`, `$_FILES` | request superglobals; REST callbacks get `WP_REST_Request` |
| Java | `HttpServletRequest.getParameter/getHeader/getInputStream/getCookies` | servlet entry points |
| JavaScript | `req.query`, `req.body`, `req.params`, `req.headers`, `location.hash/search`, `document.URL`, `postMessage` data | express/koa handlers, DOM entry |
| Go | `r.URL.Query()`, `r.FormValue`, `r.Header.Get`, `r.Body`, `mux.Vars` | `http.Handler` |

## Sinks that matter, by class

| Class | PHP | Java | JavaScript | Go |
| --- | --- | --- | --- | --- |
| SQL injection | `$wpdb->query/get_results/get_var`, `mysqli_query`, `PDO::query` with interpolation | `Statement.execute*` with concatenation | `sequelize.query` with interpolation, `knex.raw` | `db.Query(fmt.Sprintf(...))`, `db.Exec("..."+x)` |
| Command injection | `system`, `exec`, `shell_exec`, `passthru`, `popen`, backticks | `Runtime.exec`, `ProcessBuilder` | `child_process.exec/execSync`, `spawn` with `shell:true` | `exec.Command("sh","-c",x)` |
| File inclusion / traversal | `include`, `require` with request data; `file_get_contents`, `fopen`, `unlink` | `new File*`, `Paths.get`, `Files.*` | `fs.readFile/writeFile` with joined path | `os.Open(filepath.Join(base, x))` |
| Deserialisation | `unserialize` | `ObjectInputStream.readObject` | `node-serialize`, `funcster` | `gob.Decode` on untrusted input |
| Code injection | `eval`, `create_function`, `assert` with string | `ScriptEngine.eval` | `eval`, `new Function`, `vm.runIn*` | `plugin.Open` on user path |
| XSS (reflected) | `echo`/`print` of request data | `getWriter().write` of request data | `res.send`/`res.write` with concatenated HTML | `w.Write([]byte(x))` into `text/html` |
| XSS (DOM) | n/a | n/a | `innerHTML`, `outerHTML`, `insertAdjacentHTML`, `document.write`, `jQuery.html()` | n/a |
| SSRF | `wp_remote_get`, `curl_exec`, `file_get_contents` with URL | `URL.openConnection`, `HttpClient` | `fetch`, `axios`, `http.get` with request URL | `http.Get(x)` |
| Open redirect | `wp_redirect`, `header('Location: ...')` | `sendRedirect` | `res.redirect` | `http.Redirect` |
| Template injection | Twig/Blade `render` with request data | FreeMarker/Thymeleaf `process` | `ejs.render`, `handlebars.compile` on request data | `template.HTML(x)`, `html/template` with `template.HTML` |
| Path / object authz | handler using request id with no `current_user_can`/ownership check | handler using request id with no `@PreAuthorize` | route using `req.params.id` with no ownership check | handler using `mux.Vars(r)["id"]` with no membership check |

## What this map does not do

It names sinks and sources; it does not decide reachability. A hit is a candidate for a human
read, not a finding. The proof harness measures each tool against planted defects so the map's
gaps are known rather than assumed: semgrep's registry rules miss `include $_GET[...]` in PHP,
`Runtime.exec` in Java and `exec` in JavaScript, and the local rules in `rules/` cover exactly
those three. Run both.
