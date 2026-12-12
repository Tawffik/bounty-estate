# Core code audit: the reproduction is the finding, and the refuter is the build

Read this before a lane opens a programme whose asset is a source repository rather than a host. This class reaches code:
the surface is a code path, the tool is a compiler and a test harness, and a request and its response are not the evidence
a reviewer accepts. It is the shape of `programmes/firo` (Firo's core-code bounty, `state: candidate`), and of any
programme that scopes "the master branch of a repository".

**Ids here are local to this file** (`CC-1` onwards) and do not consume the class-axis `C` space.

**CONFIRMED BY: none.** No lane in this estate has opened a core-code programme yet, so every row's evidence is public
sources and nothing here is measured knowledge. The first lane to run it writes the row that changes this paragraph.

**The first test, and the only one that counts.** Build the repository at the commit the programme names, and make the
reproduction run. A claim that cannot be executed is not a finding in this class, whatever it says about the code.

**What this class is.** A vulnerability in a project's own source code, found by reading the code and proved by running
it. The asset is a repository branch at a commit, the evidence is a proof of concept an engineer can execute, and no
HTTP request is the finding. It is the shape of `programmes/firo` (Firo's core-code bounty), and of any programme that
scopes "the master branch of <repo>".

**Why it is not one of the classes in this folder.** Every other class here names a request surface: SSRF, SQLi, IDOR,
XSS, upload, race, smuggling. They reach a running service and the evidence is a request and its response. This class
reaches source: the surface is a code path, the tool is a compiler and a test harness, and a "request/response pair" is
not the evidence a reviewer accepts.

## 0. The shapes this file holds

| ID | Primitive | Class | Precondition it needs | Shape, where the source gives one | Provenance | Source | Tested against | Result |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CC-1 | A defect in a project's own source, proved by a reproduction that runs at a named commit | core code audit | A programme that scopes a repository branch, a local build of it, and a reproduction a reviewer can execute | No request line exists for this class and none is borrowed from another: the artefact is a build and a reproduction, and the evidence is the commit, the file and line, and the run. The row says that rather than dressing a request as the proof [A: none] | P | no public source was read to write this row: the bar is the programme's own, `programmes/firo/scope.json` | - | - |
| CC-2 | A refuter: the maintainer's own test or a second build that contradicts the claim before it is sent | core code audit | The same build, plus the project's test suite or a second configuration of it | The refutation is run first, on the same commit, and its output is kept whether it refutes or not. A claim that survives it is the one that leaves the lane. No request line: the tool is the build and the test harness [A: none] | P | the same programme bar, and `_shared/SUBMISSION-RULES.md` SR-01 | - | - |

**What a finding in this class must carry.** The programme sets the bar and it is higher than a report's:

1. The exact commit the reproduction was run against, not a branch name.
2. File paths and line numbers for every claim about the code.
3. A proof of concept an engineer can run: test code, transaction data, a script, or numbered steps that execute.
   Pseudocode and prose descriptions of what would happen do not count.
4. Observed behaviour against expected behaviour, both measured.
5. An impact path in the programme's own terms, tied to the code that fails.

**What a lane needs before it opens one.** A local build of the repository and a way to run the reproduction. For a
node that means building from source and running a local network; the cost is compute and build time, not money, and
nothing is tested against a live service. A lane without a working build cannot produce evidence in this class, so the
build is the first artefact, not the last.

**What has been tried.** Nothing. No lane in this estate has opened a core-code programme yet, so there is no attempt
row here to read, and this file says that rather than implying a history. The first lane to open one writes the attempt
that fills this line.

**How it connects to what is already decided.** A-01 (a finding is verified only when a proof of concept runs in an
isolated sandbox) is this class's evidence rule stated for every class. A-06 (a reviewer whose job is to disprove the
finding before it leaves the lane) is the last check before a report is mailed, and in this class a fabricated reference
is not a quality problem but a banning one: Firo's published terms make a reference to code that is not in master, or a
fabricated proof of concept, grounds for a permanent ban (`_shared/SUBMISSION-RULES.md`, SR-01).

## CC-1 The falsifier: the build, and the reproduction that fails without the bug

**What closes it.** Either the reproduction does not run, or it runs and the boundary holds, or the code it names is not in
the commit the programme names. Each of those is the end of the claim, not a reason to widen it.

**What it needs from us that no HTTP class needs.** A working local build, pinned to the programme's commit, and a
harness that runs the reproduction. The build is the first artefact of the lane, not the last: a lane without it cannot
produce evidence here at all, and an attempt that names code it never compiled is the defect Firo bans permanently.

**The evidence a reviewer accepts.** The exact commit, file paths and line numbers, a proof of concept that executes,
observed against expected behaviour, and an impact path in the programme's own terms. Pseudocode and prose descriptions
of what would happen are explicitly not a proof of concept.

**What this class does not cover.** A bug in a third-party dependency that is not reachable through the project's own code
paths, and a defect the programme has already published a fix or mitigation for. Both are out of scope on the programme
that prompted this file, and neither is a finding to argue about.

<!-- knowledge-class-axis:begin - generated by scripts/knowledge-class-axis.py from _knowledge/classes/PRIMITIVES.md; do not edit -->
## 6. The class-axis rows for this family

The class axis holds no row for this class yet. Its rows are the file's own, above, and the
missing row is a gap in the axis rather than a pointer this file forgot: it is listed in
`scripts/knowledge-class-axis.py` as unclaimed, so the number of rows nothing reaches is visible.

<!-- knowledge-class-axis:end -->
