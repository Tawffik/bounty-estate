---
name: expression-language-injection
description: Use when a Java application evaluates an expression built from input - a view name, a message key, a template parameter - and `${...}` or `#{...}` comes back evaluated rather than printed.
triggers: [el injection, expression language, spel, jsf, spring, view name, message key, javax.el]
class: [axis gap: injection; none in the axis; class-techniques.md C7 injection row]
owner: AT-06 class knowledge
used-by: api, web-front
feeds: [playbooks/ssti.md, playbooks/deserialization-java.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/api-contract-first.md]
---

# expression-language-injection

No verified public case exists for this class in a form that survived reading. The searches on 2026-12-10 ("SAP Commerce
Cloud expression language injection CVE", "expression language injection EL research Java Spring") returned
CVE-2026-58231 for SAP Commerce Cloud, whose CWE is code injection through an authorization gap rather than an expression
language, and otherwise research without an identifier. Both are recorded in `playbooks/CASE-LEDGER.md`. The file stands
on the research and its benchmark, and it says so rather than borrowing a case from a neighbouring class.

The Java half of this estate is the OCC back end and its admin tooling [I, `programmes/superdrug/SYSTEM-MAP.md` section 1],
so the class is plausible here in a way that template injection on the Angular front is not. No route is confirmed. The
candidates are parameters that name a view or a page (`view=`, `page=`, `template=`), message keys passed to a Spring
message tag, and any admin export that builds a filename from a parameter.

## WHEN TO USE

- A parameter names something the Java view layer resolves: a view, a page, a template, a message key, a locale.
- `${7*7}` or `#{7*7}` in that parameter returns `49`.
- An error names the engine: `javax.el.ELException`, `SpelEvaluationException`, `PropertyNotFoundException`,
  `ognl.MethodFailedException`.
- The stack is Spring, JSF, Struts or Thymeleaf, the normal shape of a Java commerce back end.

## THE PRIMITIVE

Expression language is evaluated at render time, and a value that reaches the expression position becomes code rather than
data. Three variants matter: `${...}` in JSP and JSF, `#{...}` in JSF and Spring, and SpEL inside Spring's own annotations
and view resolution. The Spring view-manipulation shape turns a parameter into execution without any template file of your
own: a view name the resolver treats as an expression, resolved against a controller the application already ships.

## THE REAL CASE

None verified. Queries run on 2026-12-10: "SAP Commerce Cloud expression language injection CVE" and "expression language
injection EL research Java Spring". The SAP result is CVE-2026-58231, whose CWE is code injection through an
authorization gap rather than an expression language, and it belongs to `playbooks/bfla.md`. Everything else returned was
research without an identifier: Minded Security's EL-to-shell write-up, the OWASP CWE-917 page and Veracode's Spring view
manipulation research, which are cited in SOURCES as research rather than as a case. The reason is recorded in
`playbooks/CASE-LEDGER.md`.

What the file stands on instead is the escaped-field pair in THE CONTROL: one field evaluates `${7*7}` and the other
prints it, and that pair is a positive answer rather than a refusal.

## THE TEST

1. Baseline the parameter with a valid value and with an invalid one, raw body saved. That is the artifact.
2. Arithmetic probe, one syntax per request: `${7*7}`, `#{7*7}`, `*{7*7}`, `%{7*7}`. The one returning `49` identifies the
   family, and the response must be read raw rather than through a browser.
3. Engine fingerprint: `${7*'7'}` returning `7777777` indicates string concatenation in one family, `49` the numeric
   coercion of another. Record which, because the payload grammar depends on it.
4. One read-only capability proof in the engine's own language: a system property (`os.name`, `user.dir`) or a
   multiplication of two server-side values. No filesystem, no process.
5. View-name arm where the parameter is a view: a view name the resolver evaluates, aimed at a controller the application
   already exposes, with the response showing that controller's output. Veracode's write-up documents the safe cases that
   kill this arm (a `ResponseBody` return, a redirect, an already-processed response), so check for them before reporting.
6. Confirm on a second parameter or a second account before writing the finding.

**Artifact the attempt carries.** The raw body for each syntax probe, the fingerprint, and one capability proof with its
request line and timestamp.

**Stop condition.** Stop at the capability proof, exactly as `playbooks/ssti.md` says and for the same reason: on a
commerce back end the escalation path runs through the application's own classpath, and proving it is the report's job,
not the lane's.

## THE CONTROL

- **The same expression in an escaped field.** A field the application escapes prints `${7*7}` literally. That pair is the
  positive answer.
- **The engine's own exception.** `PropertyNotFoundException` naming your expression proves the expression was parsed.
- **The plain baseline.** Step 1 unchanged in the same session.

The edge gate is `playbooks/edge-vs-app.md` and is not restated.

## FALSE POSITIVES

- **Client-side evaluation.** A JavaScript framework evaluates `${...}` in a template literal on the page. Read the raw
  response.
- **An error page that echoes the expression.** The exception message contains your string because it was logged, not
  because it was evaluated. Look for a computed value, not the payload.
- **A parameter the application ignores.** A 200 with an unchanged body is not an evaluation.
- **A WAF normalising the braces.** Gate first, then `playbooks/bypass-encoding-and-filters.md`.
- **A Spring Whitelabel error page.** It renders for any 500 and says nothing about the expression.

## WHAT IT PAYS

Remote code execution on the Java application server, which on this estate is the OCC node: order data, customer records
and the credentials the node holds. It ranks with `playbooks/ssti.md` and carries the same stop rule.

## BENCHMARK

Accepted:

- The raw response with `49` in it, and the escaped twin in a different field, in the same session.
- The engine identified with the fingerprint that identified it.
- One capability proof that is not a shell, and a statement of what the engine can reach from there.
- The view-resolution path named where the arm is a view name, including which of the safe cases was ruled out.

Rejected:

- A `${...}` that rendered in a browser, with no raw-response check.
- An exception message containing the payload, with no computed value.
- A shell as the proof.
- A Whitelabel error page presented as evidence of evaluation.
- A case borrowed from a different CWE: an authorization gap that leads to code injection is `playbooks/bfla.md`, not this
  file, and the ledger records why the SAP record was not used here.

## SOURCES

- [S1] https://blog.mindedsecurity.com/2015/11/reliable-os-shell-with-el-expression.html - the EL-to-command escalation
  shape and the reason a one-line payload is the reliable one.
- [S2] https://community.owasp.org/vulnerabilities/Expression_Language_Injection - the CWE-917 framing and the Spring
  message and eval tag examples that tell you where the expression position is.
- [S3] https://www.veracode.com/blog/secure-development/spring-view-manipulation-vulnerability/ - step 5, the view-name
  arm, including the safe cases that decide whether the route is exploitable at all.
- [I] Java surface: the OCC back end and its admin tooling (`programmes/superdrug/SYSTEM-MAP.md` section 1, read
  2026-12-10). No route confirmed, no verified case found (search recorded in `playbooks/CASE-LEDGER.md`).
