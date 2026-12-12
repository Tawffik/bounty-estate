# video-harness

Recorded video evidence for findings that need to show what actually happened:
a real browser session, a live proxy capture beside it, and a caption burned in
at the bottom of every segment that says what is happening and what it proves.

Fixed path: `/downloads/video-harness`
Fixed entry point: `python3 run.py --steps <steps.json> --out <dir>`

A new video is a new **steps file**, never a new script.

---

## Quick start

```bash
cd /downloads/video-harness
python3 run.py --steps steps/selftest-demo.json --out out/_selftest/demo
```

That starts a local target, a mitmproxy capture, records Chrome, composites the
two panes with captions, and then verifies the result. Exit code is 0 only if
the verifier passes.

To point it at a real target, put the URL in the steps file (`goto` step) and
drop `vh/target_server.py` from the loop by editing `run.py`'s `--steps` target
or by starting your own server; the driver only needs `--base-url`.

## What one run produces (`--out` dir)

| file | what it is |
| --- | --- |
| `<name>.mp4` | the deliverable: 1920x1080, h264 high, yuv420p, faststart |
| `proxy.jsonl` | raw capture evidence: one JSON object per request, headers + base64 bodies |
| `proxy_summary.json` | the requests that matter, static assets folded away |
| `session.webm` | the untouched browser recording |
| `events.jsonl` | every step with wall-clock and session-relative time |
| `timeline.json` | wall clock -> video time alignment (slate-anchored) |
| `captions.json` | the caption segments, wrapped and fitted |
| `term.mp4` | the secondary (capture) pane, rendered from `proxy.jsonl` |
| `shots/*.png` | named screenshots at marked points |
| `verify/verify.json` | the verifier's report, plus every frame it inspected |
| `manifest.json` | every artifact with its sha256 |

## Steps file

JSON. Every step is data:

```json
{"action": "click", "selector": "#btn-status", "caption": "what this proves",
 "dwell_ms": 2600, "screenshot": "status"}
```

| field | meaning |
| --- | --- |
| `action` | `goto`, `click`, `fill`, `press`, `hover`, `scroll`, `wait`, `wait_for`, `expect_text`, `screenshot`, `eval` |
| `caption` | burned in from this step's start until the next captioned step starts |
| `dwell_ms` | how long the step stays on screen (default `default_dwell_ms`, 2600) |
| `screenshot` | name -> `shots/<name>.png` |
| `selector`,`value`,`key`,`url`,`ms`,`dy`,`expression`,`contains` | action arguments |
| `settle_ms`, `timeout_ms`, `wait_until` | timing knobs |

Top level: `name`, `viewport` (default `[1280,720]`), `default_dwell_ms`,
`slate_ms`.

Rules the harness enforces for you:

- **Captions must fit.** They are wrapped with the real font metrics to the safe
  width, shrink once if needed, and the build aborts if a caption cannot be made
  to fit in two lines. You cannot ship an overflowing caption.
- **Every caption needs screen time.** A segment shorter than 0.4s is a build
  error; raise `dwell_ms`.
- **The clock is real.** A running `t=MM:SS.t` is burned into every frame and
  the verifier checks it against the frame's actual position.

## How it works

1. `vh/target_server.py` - the demo target, in-process, `127.0.0.1` only.
2. `vh/proxy_addon.py` - mitmproxy addon, JSONL evidence.
3. `vh/driver.py` - Playwright + the installed `google-chrome`
   (`channel="chrome"`), records the session, paints a solid `#1f6feb` slate as
   the first frame, runs the steps, writes `events.jsonl`.
4. `vh/align.py` - finds the slate in the recording and maps wall-clock step
   times onto video time. A negative offset is normal: the recording starts at
   the slate, which is painted after the session clock starts.
5. `vh/terminal_pane.py` - renders the capture pane from `proxy.jsonl`, on the
   video timeline, so a line appears when that request actually happened.
6. `vh/captions.py` - segments + wrapping + fit check.
7. `vh/compose.py` - ffmpeg. Main pane 1352x760 at (24,84), secondary pane
   496x760 at (1400,84), caption band 896..1080, title strip on top. All static
   text goes through `drawtext=textfile=` so no URL or caption ever has to
   survive a round of ffmpeg escaping.
8. `vh/verify.py` - **independent of the compositor.** It reads the mp4, pulls a
   frame at every caption boundary (start+0.25s, middle, end-0.25s), finds the
   ink by pixel statistics, and OCRs it with tesseract. It fails on: missing
   ink, ink touching a frame edge (clipping/overflow), glyph height under 26px,
   contrast under 4.5:1, caption words not read back, a clock that is absent or
   more than 2s off, a blank pane, or a clip that never changes.

Layout constants live in `vh/config.py`; change them there, not in the ffmpeg
filter.

## Individual stages

Each stage runs on its own, useful when re-compositing without re-recording:

```bash
python3 -m vh.proxy_summary --log out/demo/proxy.jsonl          # table
python3 -m vh.proxy_summary --log out/demo/proxy.jsonl --body 2  # one response body
python3 -m vh.align  --events out/demo/events.jsonl --video out/demo/session.webm --out out/demo/timeline.json
python3 -m vh.terminal_pane --log out/demo/proxy.jsonl --timeline out/demo/timeline.json --out out/demo/term.mp4
python3 -m vh.captions --events out/demo/events.jsonl --timeline out/demo/timeline.json --out out/demo/captions.json
python3 -m vh.compose --video out/demo/session.webm --secondary out/demo/term.mp4 \
    --captions out/demo/captions.json --out out/demo/demo.mp4
python3 -m vh.verify --video out/demo/demo.mp4 --captions out/demo/captions.json --out out/demo/verify
```

## Environment

**Required on any machine that runs the harness** (it fails with FileNotFoundError without them):
`ffmpeg` and `ffprobe` (compose and verify), `tesseract` (verify reads the frames back by OCR),
`mitmdump` (from `pip install mitmproxy`), and a system Chrome (`google-chrome`). On a Debian or
Ubuntu box: `sudo apt-get install -y ffmpeg tesseract-ocr`. `.github/workflows/capture.yml` installs
the two apt packages itself; a GitHub runner has Chrome already.

Already installed on the Instinct box: ffmpeg 8.1, python3, node, google-chrome, `PIL`, `numpy`,
`tesseract`. Installed for this harness: `pip install playwright mitmproxy`
and `python3 -m playwright install ffmpeg` (Playwright's own chromium is not
needed; we drive the system Chrome).

## Signed-in sessions

Two fields, both relative to the steps file, and one step action:

```json
{"storage_state": "auth/local.json", "storage_state_out": "auth/local.json"}
{"action": "require_signed_in", "selector": "#whoami", "contains": "signed in as demo"}
```

- `storage_state` loads a saved Playwright session into the browser context
  before the first step. If the file does not exist the run refuses to start.
- `storage_state_out` writes the session back at the end, so the next run starts
  signed in.
- `require_signed_in` is the guard: if the selector never shows the expected
  text, the run stops with exit 2 and **no video is produced**. A recording that
  cannot prove the session is live would look successful while showing a login
  page, which is worse than a failed run.

`steps/login.json` records a real sign-in and saves the state.
`steps/resume.json` reuses that state with no login and opens the protected page
on the first navigation. Both are in `samples/`.

Session state is a credential. `steps/auth/` is in `.gitignore`; never commit it.

## Limits worth knowing

- **Signed-in sessions need a saved storage state.** A steps file that names
  `storage_state` gets a fresh profile with that state loaded; a run that needs a
  login must name `storage_state_out` to mint one first. Nothing signs in on its
  own: a target whose login needs a person, a code or a captcha still needs a
  recorded login run before the PoC run.

- **HTTPS works, with one caveat.** Chrome trusts mitmproxy's certificate through
  its SPKI list, so TLS checking stays on for everything else. Against a
  self-signed local target, `--https` also lets mitmproxy skip verifying that one
  upstream certificate; against a real target with a valid certificate nothing
  is skipped.
- Chrome bypasses the proxy for loopback by default; the driver passes
  `--proxy-bypass-list=<-loopback>` so `127.0.0.1` traffic is captured too.
- mitmproxy is started with `allow_hosts` limited to the target host, so the
  log stays clean instead of filling with browser phone-home traffic.
- One recording at a time per run; ports are picked dynamically.
- 1080p encode on one core runs roughly at real time: a 20s clip takes ~25s.

## Citing a video in a report

Cite the `proxy.jsonl` (or `proxy_summary.json`) as the evidence and the mp4 as
the demonstration. The log is the source of truth for what was sent and
returned; the video is what shows it happening. `manifest.json` carries the
sha256 of both, so a claim can be tied to exact bytes.

## HTTPS

HTTPS targets are captured. mitmproxy mints its own CA in the run's confdir, and
the driver hands Chrome `--ignore-certificate-errors-spki-list=<spki of that CA>`,
so Chrome accepts mitmproxy's certificate and nothing else; TLS checking stays on
for every other certificate. No steps file mentions any of this.

```bash
python3 run.py --steps steps/https.json --out out/https --https
```

`--https` serves the built-in demo target over TLS with a self-signed certificate
(for the local proof) and lets mitmproxy skip verification of that one upstream
certificate. Against a real target with a valid certificate, drop `--https` and
keep the steps file's `https://` URL; the CA flag alone is enough.

Proof on file: `samples/https/proxy.jsonl` holds a decrypted
`POST https://127.0.0.1/api/note` with its request body.
