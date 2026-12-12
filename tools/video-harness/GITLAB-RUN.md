# GitLab Maven registry: harness run sheet

For the lane that owns `tools/video-harness`. This is the step file the GitLab report needs before it is filed, because GitLab's published rule requires "screen captures, videos, and logs showing vulnerabilities against your own GitLab installation" and the report currently has a transcript only.

- Steps file: `tools/video-harness/steps/gitlab-maven.json` (delivered beside this sheet as `gitlab-maven.json`, 4,995 bytes).
- Everything below was written from the report, `programmes/gitlab/findings/maven-virtual-registry/report-v2.md`, whose section 6 holds the exact ids used here. Nothing in the step file invents a fact that is not in the report.

## What has to exist before the run

1. **The two groups still exist.** `h1-vr-registry` (top-level, id 149401701, holds the Maven virtual registry `h1-vr-maven`, id 2001357, and its local upstream pointing at group B) and `h1-vr-source` (top-level, id 149401185, holds project `maven-demo`, id 89834697, Private, package `com.h1lab.demo 1.0.0`). Both were created 2026-12-03 on 30-day Ultimate trials. If a trial has lapsed, the registry answers 404 and the run proves nothing: recreate first, and if the package or the upstream has to be recreated, update the ids in the step file from the new report section 6.
2. **A saved session for the guest.** `steps/gitlab-guest.json` must be minted first by a login run, because the harness never signs in by itself:

```json
{"name":"gitlab-login","storage_state_out":"auth/gitlab-guest.json","steps":[
 {"action":"goto","url":"https://gitlab.com/users/sign_in"},
 {"action":"fill","selector":"#user_login","value":"tawfiksoliman-h1guest","dwell_ms":800},
 {"action":"fill","selector":"#user_password","value":"<from the vault>","dwell_ms":800},
 {"action":"click","selector":"[name='commit']","dwell_ms":3000},
 {"action":"require_signed_in","selector":".qa-user-avatar","contains":""}
]}
```

The password never goes in a file that is committed. `steps/auth/` is gitignored and the session state is a credential: keep it there.

3. **Run it against the real target**, not the demo server:

```bash
cd /downloads/video-harness
python3 run.py --steps steps/gitlab-maven.json --out out/gitlab-maven --base-url https://gitlab.com
```

No `--https` flag: the target has a valid certificate, so the harness's CA is enough and nothing is skipped.

## Expected on-screen result, step by step

| Step | What must be on screen | If it is not |
| --- | --- | --- |
| 1 goto gitlab.com | GitLab signed in, the guest's avatar visible top right | Session stale: re-run the login run |
| 2 require_signed_in | nothing new; the run stops with exit 2 and produces no video if the avatar is missing | Selector drift. `.qa-user-avatar` is the long-lived QA hook; confirm it at record time and change the one selector if GitLab has moved it |
| 3 goto /h1-vr-source/maven-demo | GitLab's 404 page for the project | If the page loads, the guest has been added to group B and the whole premise is gone. Stop and report |
| 4 expect_text "not found" | the 404 page held for a beat | GitLab's wording may differ ("Page not found"). Match the live wording at record time |
| 5 eval, registry jar | black overlay: `HTTP 200`, `content-type: application/java-archive`, `bytes: 560`, `sha256: 0551ea5c...d479423` | A 400 means the request carried a browser navigation Accept header. The step uses `fetch()` from the gitlab.com origin, which sends `*/*`; if it still 400s, the lane should log the response headers into the overlay and report back rather than retry blindly. A 401 means the session is not the guest. A 404 means the registry or the upstream is gone |
| 6 wait_for #proof | the overlay stays on screen with the numbers legible | If `eval` does not await promises in the lane's build, the `wait_for` carries the timing and the overlay fills in when the fetch returns. If `eval` refuses async expressions entirely, say so: the fallback is a tiny static HTML page served from the harness and opened on gitlab.com's origin, which same-origin rules do not allow, so the honest fallback is to record the three requests from the proxy pane alone and say in the report that the video shows the requests and the log holds the bodies |
| 7 eval, project packages API | overlay: `HTTP 404` and the error body | 200 means the guest can read the project's packages, which contradicts the report. Stop |
| 8 eval, group B API | overlay: `HTTP 404` | as above |
| 9 end | last caption, clock running | the verifier fails the build if any caption cannot be read back |

## Rule 17 (`_shared/OWNER-RULES.md`, read 2026-12-06)

The owner's standard is stricter than GitLab's evidence rule, and this step file is built for it: the proof replays without us, recorded live in a real browser against the live target, tooling on screen and set up before recording, and nothing that looks produced rather than performed.

- **One continuous take.** No compositing, no cuts. The harness's one addition is the capture pane beside the browser, rendered from the proxy log on the same timeline, so a request and its response appear in the same second they happened. That is the tooling on screen.
- **Tooling from the first frame.** The capture pane is always there. If the lane can also open devtools in the main pane, do it before step 1, not after.
- **Real browser, real target.** System Chrome through Playwright, gitlab.com, a signed-in session, no mock server, no fixture.
- **Replayable by someone else.** The steps file is the whole procedure and `proxy.jsonl` is the source of truth for every request, status and body, so the next lane can re-run it and compare bytes.
- **Version B needs one more step in the same take.** If the revoke test is being run, do not record two videos: add the revoke and the re-pull to this file and record once. One take that shows the 200, the revocation, and the 200 again is the strongest artifact this candidate can have.

## What the video proves, and what it does not

- It proves, in one continuous session, that the same Guest account reads the jar through the registry and is refused by the project and the group that own it. That is the finding.
- It does not prove who configured the upstream, and it should not try to: the report's section 8 already says the configuration needed legitimate rights on both groups, and the gap is in who can read afterwards.
- The 560-byte jar is the smallest honest artifact. Do not substitute a larger package: the sha256 in the report is the one on screen.

## After the run

- Cite `proxy.jsonl` as the evidence and the mp4 as the demonstration, which is the harness's own rule. `manifest.json` carries the sha256 of both.
- Put the mp4's Drive id and sha256 into the GitLab package's evidence table, replacing the row that currently says the artifact is a transcript by reference only.
- The transcript snippet stays in the report as well. It is the same requests in text form, and a triager who cannot play a video can read it.
