---
name: deserialization-java
description: Use when a Java application accepts serialized data - a session cookie, a view state, an RMI or JMS message, a cache entry, an HTTP parameter carrying a byte stream - and the question is whether a gadget chain is reachable from it.
triggers: [deserialization, java serialization, ysoserial, gadget chain, viewstate, rmi, jms, readobject]
class: [axis gap: injection; none in the axis; class-techniques.md C7 injection row]
owner: AT-06 class knowledge
used-by: api, closer
feeds: [playbooks/expression-language-injection.md, playbooks/upload-parser.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/api-contract-first.md]
---

# deserialization-java

This class has a verified case inside the product this estate runs, which is rare and worth using: the flaw was in a
Hybris extension, not in a library the estate happens to import. No route is confirmed here. The candidates are any
endpoint that accepts a serialized Java object (a session, a view state, an RMI or JMS surface), the OCC admin paths the
case names, and any cache or session store the application reads back.

## WHEN TO USE

- A parameter, cookie or header carries a byte stream that the application decodes: `rO0AB` (base64 of a Java serialized
  stream), `aced0005` (the raw magic), or a framework-specific blob like a JSF `ViewState`.
- An error names the mechanism: `java.io.InvalidClassException`, `ClassNotFoundException` during a request,
  `ObjectInputStream`, `readObject`.
- The stack is Java and the application has a legacy integration: RMI, JMS, JMX, a remote cache, an SSO assertion.
- A dependency list includes a library with a known gadget (CommonsCollections, Spring, Groovy, Rome, XStream).

## THE PRIMITIVE

`ObjectInputStream.readObject()` reconstructs an object graph from bytes, and the classes on the receiving classpath decide
what happens during reconstruction: `readObject`, `readResolve`, `finalize` and the setters of the object being rebuilt.
A gadget chain is a sequence of such classes that ends in a side effect, usually a command. The vulnerability is the
deserialisation of untrusted bytes; the chain is what makes it exploitable, which is why a payload that deserialises
without a chain is a crash and not a finding.

## THE REAL CASE

**CVE-2019-0344, SAP Commerce Cloud (virtualjdbc extension), versions 6.4, 6.5, 6.6, 6.7, 1808, 1811 and 1905**: "Due to
unsafe deserialization used in SAP Commerce Cloud (virtualjdbc extension) ... it is possible to execute arbitrary code on a
target machine with 'Hybris' user rights, resulting in Code Injection." Read at
https://cveawg.mitre.org/api/cve/CVE-2019-0344

Three things in that record shape the test. The flaw is in a *named extension*, so the surface is a component to enumerate
rather than a parameter to fuzz (step 1). The execution context is the application's own service account, which decides the
severity (step 6). And the class needs a chain on the target's classpath, which is why step 4 is a read-only proof rather
than a payload list.

## THE TEST

1. Find the deserialisation surface from the application's own artefacts: a cookie or parameter whose value starts with
   `rO0AB`, an extension named in the product's configuration, an integration endpoint in the contract. That list is the
   artifact.
2. Confirm the format without a payload: send a truncated stream (`aced0005` alone) and read the error. A
   `StreamCorruptedException` proves the parser is there and reading your bytes.
3. Classpath reconnaissance, read-only: a stream naming a class that certainly exists (`java.lang.String`) and one that
   certainly does not. A `ClassNotFoundException` naming your class proves the receiver instantiates what you name, which
   is the precondition for any chain.
4. One benign proof of influence: a serialized object of a class the application already uses, changed in a single field,
   whose effect is visible in the response. No gadget, no command.
5. Chain research offline only: match the dependency versions you recorded in step 1 against published chains. Nothing is
   sent to the target at this stage.
6. If the programme accepts a chain proof, one command with no side effect, in the context the case describes, and stop.
7. Confirm the surface is the application's and not a test harness by repeating step 2 on a second host.

**Artifact the attempt carries.** The surface list from step 1, the parser error from step 2, the class-instantiation
answer from step 3, and the dependency versions.

**Stop condition.** The class is proved by steps 2 and 3 plus one visible field change. A gadget chain that runs a command
on a production host is the highest-risk thing this library can do, and it is only run where the programme's rules say so
in writing, with one harmless command, and never as a way to "confirm" what steps 2 and 3 already showed.

## THE CONTROL

- **The truncated stream.** A parser error from the application's own framework is the positive answer that it reads the
  format at all.
- **A class that exists against one that does not.** The pair of `ClassNotFoundException` results is the control for
  step 3, and it is stronger evidence than any payload.
- **A signed or encrypted blob.** Where the value is signed, tampering produces a signature error rather than a class
  error, which closes the surface honestly.

The edge gate is `playbooks/edge-vs-app.md` and is not restated.

## FALSE POSITIVES

- **A 500 on any malformed cookie.** The application rejects the format before deserialising; the error names a codec, not
  a class.
- **A base64 string that merely looks like `rO0AB`.** Decode it before concluding anything.
- **A framework that validates a signature first.** The signature error is a negative with a control.
- **A class error from a different parser** (a JSON or XML binder naming a class), which is not Java serialisation.
- **A known chain in a dependency that the application never deserialises from user input.** Reachability is the finding,
  not the dependency version.

## WHAT IT PAYS

Remote code execution as the application's service account, which on this estate is the account that owns the commerce
data. The SAP record describes execution "with 'Hybris' user rights", which is the whole application.

## BENCHMARK

Accepted:

- The surface named, the format proved by a parser error, and class instantiation proved by the exists/does-not-exist
  pair.
- The dependency versions, so triage can match a chain without you running one.
- Where a command was run, the exact single command, its output, and the programme's written permission for it.
- The service account the code ran as.

Rejected:

- "ysoserial payload returns 500" with no parser error and no class evidence.
- A chain executed on production without written permission, which is a scope violation regardless of the finding.
- A dependency version presented as a vulnerability with no reachable surface.
- A signature error reported as deserialisation.
- A full shell or a persistence mechanism as the proof.

## SOURCES

- [S1] https://cveawg.mitre.org/api/cve/CVE-2019-0344 - SAP Commerce virtualjdbc unsafe deserialization to code execution,
  the case this file is modelled on.
- [S2] https://portswigger.net/web-security/deserialization - the format, the parser errors and the gadget reasoning that
  steps 2 to 4 follow.
- [I] `_shared/INSTALL-webapp.md` - `ysoserial-all.jar` and `phpggc` are installed on the webapp box, so chain research
  is offline work as step 5 requires.
