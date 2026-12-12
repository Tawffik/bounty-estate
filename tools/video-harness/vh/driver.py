"""Playwright recording driver.

Drives Chrome (the installed google-chrome, not a bundled chromium) through a
list of steps read from JSON, records the whole session to video, and writes
named screenshots at marked points. No step logic lives in this file: a new
video is a new steps file.

    python3 -m vh.driver --steps steps/selftest-demo.json --out out/_selftest/demo \
        --base-url http://127.0.0.1:8099 --proxy-port 8080

Step schema (all fields except `action` are optional):
    action      goto | click | fill | press | wait | wait_for | screenshot |
                expect_text | scroll | eval | hover
    caption     text burned into the video while this step is on screen
    dwell_ms    how long to hold after the action (default: spec.default_dwell_ms)
    selector, url, value, key, ms, dy, expression, contains, wait_until, timeout_ms
    screenshot  name -> shots/<name>.png

Outputs (in --out):
    events.jsonl    every step with its wall-clock and session-relative time
    session.webm    the recording
    shots/*.png     named screenshots
"""
import argparse
import json
import shutil
import time
import traceback
from pathlib import Path

from . import config


SLATE_HTML = """<!doctype html><html><body style="margin:0;height:100vh;display:flex;
align-items:center;justify-content:center;background:#1f6feb;color:#ffffff;
font:600 46px system-ui,-apple-system,Segoe UI,sans-serif;letter-spacing:.5px">
video-harness &middot; recording</body></html>"""


class StepFailed(Exception):
    pass


class SessionRequired(Exception):
    """The step needed a live signed-in session and did not get one."""


def _resolve(url: str, base_url: str) -> str:
    if url.startswith("http://") or url.startswith("https://") or url.startswith("data:"):
        return url
    return base_url.rstrip("/") + "/" + url.lstrip("/")


def _do(page, step, base_url, shots_dir):
    """Execute one step. Returns a dict of details for the event log."""
    a = step.get("action")
    t = step.get("timeout_ms", 30000)
    if a == "goto":
        url = _resolve(step["url"], base_url)
        page.goto(url, wait_until=step.get("wait_until", "load"), timeout=t)
        page.wait_for_timeout(int(step.get("settle_ms", 350)))
        return {"url": page.url, "title": page.title()}
    if a == "click":
        page.click(step["selector"], timeout=t)
        return {"selector": step["selector"]}
    if a == "fill":
        page.fill(step["selector"], step.get("value", ""), timeout=t)
        return {"selector": step["selector"], "value": step.get("value", "")}
    if a == "press":
        page.press(step["selector"], step.get("key", "Enter"), timeout=t)
        return {"selector": step["selector"], "key": step.get("key", "Enter")}
    if a == "hover":
        page.hover(step["selector"], timeout=t)
        return {"selector": step["selector"]}
    if a == "scroll":
        page.mouse.wheel(0, int(step.get("dy", 300)))
        return {"dy": step.get("dy", 300)}
    if a == "wait":
        page.wait_for_timeout(int(step.get("ms", 500)))
        return {"ms": step.get("ms", 500)}
    if a == "wait_for":
        page.wait_for_selector(step["selector"], timeout=t)
        return {"selector": step["selector"]}
    if a == "expect_text":
        sel = step["selector"]
        page.wait_for_function(
            "([s, want]) => { const el = document.querySelector(s);"
            " return el && el.textContent.includes(want); }",
            arg=[sel, step.get("contains", "")], timeout=t)
        return {"selector": sel, "contains": step.get("contains", "")}
    if a == "screenshot":
        name = step.get("screenshot") or step.get("name") or "shot"
        path = shots_dir / f"{name}.png"
        page.screenshot(path=str(path))
        return {"screenshot": str(path)}
    if a == "require_signed_in":
        sel = step.get("selector", "#whoami")
        want = step.get("contains", "")
        try:
            page.wait_for_function(
                "([s, w]) => { const el = document.querySelector(s);"
                " return el && el.textContent.includes(w); }",
                arg=[sel, want], timeout=step.get("timeout_ms", 6000))
        except Exception:
            raise SessionRequired(
                f"session required but not present: {sel!r} never contained {want!r}"
                " - the storage state is missing or expired, and the run is stopped"
                " rather than recorded")
        return {"selector": sel, "contains": want, "signed_in": True}
    if a == "eval":
        val = page.evaluate(step["expression"])
        return {"expression": step["expression"], "result": val}
    raise StepFailed(f"unknown action {a!r}")


def run(spec, out_dir, base_url, proxy_port, events_path=None, headless=True,
        ca_path=None, state_in=None, state_out=None):
    from playwright.sync_api import sync_playwright

    out_dir = Path(out_dir)
    shots_dir = out_dir / "shots"
    video_dir = out_dir / "raw_video"
    for d in (shots_dir, video_dir):
        d.mkdir(parents=True, exist_ok=True)
    events_path = Path(events_path or (out_dir / "events.jsonl"))

    if state_in and not Path(state_in).exists():
        raise SystemExit(
            f"storage_state not found: {state_in}\n"
            "The steps file asks for a signed-in session and there is no saved state"
            " to load. Record a login run first (storage_state_out), or fix the path.")

    steps = spec["steps"]
    vw, vh = spec.get("viewport", [1280, 720])
    default_dwell = int(spec.get("default_dwell_ms", 1400))

    args = [
        "--no-sandbox", "--disable-dev-shm-usage", "--disable-gpu",
        "--no-first-run", "--no-default-browser-check", "--disable-sync",
        "--disable-background-networking", "--disable-component-update",
        "--metrics-recording-only", "--mute-audio",
        "--force-device-scale-factor=1",
    ]
    if proxy_port:
        args += [
            f"--proxy-server=http://127.0.0.1:{proxy_port}",
            # Chrome skips the proxy for loopback by default; this forces it through
            "--proxy-bypass-list=<-loopback>",
        ]
        # HTTPS: exempt mitmproxy's own certificate by SPKI, so TLS checking stays
        # on for everything else. No steps file has to know about any of this.
        if ca_path and Path(ca_path).exists():
            from . import certs
            spki = certs.spki_sha256_b64(ca_path)
            args.append(f"--ignore-certificate-errors-spki-list={spki}")
            print(f"  tls      trusting proxy CA spki {spki[:16]}...", flush=True)
        else:
            print("  tls      no proxy CA found; HTTPS targets will fail", flush=True)

    failures = []
    fatal = None
    ev = open(events_path, "w", encoding="utf-8", buffering=1)

    def emit(rec):
        ev.write(json.dumps(rec) + "\n")

    session_start_wall = time.time()
    mono0 = time.monotonic()

    def now():
        return round(time.monotonic() - mono0, 3)

    video_path = None
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="chrome", headless=headless, args=args)
        ctx = browser.new_context(
            viewport={"width": vw, "height": vh},
            device_scale_factor=1,
            record_video_dir=str(video_dir),
            record_video_size={"width": vw, "height": vh},
            storage_state=str(state_in) if state_in else None,
        )
        if state_in:
            print(f"  session  loaded storage state {state_in}", flush=True)
        page = ctx.new_page()
        # First paint is a solid colour slate: an unambiguous anchor that lets the
        # aligner map wall-clock step times onto the recording's own timeline.
        page.set_content(SLATE_HTML)
        t_slate = now()
        emit({"kind": "slate", "t": t_slate, "colour": "#1f6feb"})
        page.wait_for_timeout(int(spec.get("slate_ms", 800)))
        page.on("console", lambda m: emit({"kind": "console", "t": now(),
                                           "level": m.type, "text": m.text[:500]}))
        page.on("pageerror", lambda e: emit({"kind": "pageerror", "t": now(),
                                             "text": str(e)[:500]}))
        try:
            for i, step in enumerate(steps):
                t_start = now()
                detail, ok, err = {}, True, None
                try:
                    detail = _do(page, step, base_url, shots_dir)
                    mark = step.get("screenshot")
                    if mark and step.get("action") != "screenshot":
                        path = shots_dir / f"{mark}.png"
                        page.screenshot(path=str(path))
                        detail["screenshot"] = str(path)
                except SessionRequired as exc:
                    ok, err = False, str(exc)
                    failures.append({"index": i, "action": step.get("action"), "error": err})
                    emit({"kind": "step", "index": i, "action": step.get("action"),
                          "caption": step.get("caption"), "t_start": t_start,
                          "t_end": now(), "ok": False, "error": err,
                          "detail": {}, "fatal": "session_required"})
                    print(f"  step {i} {step.get('action'):<12} FATAL: {err}", flush=True)
                    fatal = err
                    break
                except Exception as exc:  # keep recording, report at the end
                    ok, err = False, f"{type(exc).__name__}: {exc}"
                    failures.append({"index": i, "action": step.get("action"), "error": err})
                dwell = int(step.get("dwell_ms", default_dwell))
                page.wait_for_timeout(dwell)
                t_end = now()
                emit({
                    "kind": "step",
                    "index": i,
                    "action": step.get("action"),
                    "caption": step.get("caption"),
                    "t_start": t_start,
                    "t_end": t_end,
                    "t_start_wall": round(session_start_wall + t_start, 4),
                    "ok": ok,
                    "error": err,
                    "detail": detail,
                })
                print(f"  step {i} {step.get('action'):<12} {t_start:>6.2f}-{t_end:>6.2f}s "
                      f"{'ok' if ok else 'FAILED: ' + str(err)}", flush=True)
        finally:
            try:
                if state_out:
                    Path(state_out).parent.mkdir(parents=True, exist_ok=True)
                    ctx.storage_state(path=str(state_out))
                    print(f"  session  saved storage state {state_out}", flush=True)
            except Exception:
                traceback.print_exc()
            try:
                vid = page.video
                ctx.close()
                if vid:
                    video_path = vid.path()
            except Exception:
                traceback.print_exc()
            browser.close()

    if video_path and Path(video_path).exists():
        target = out_dir / "session.webm"
        shutil.move(str(video_path), str(target))
        video_path = str(target)

    session_end = now()
    emit({
        "kind": "session",
        "session_start_wall": round(session_start_wall, 4),
        "duration_wall": session_end,
        "video": video_path,
        "viewport": [vw, vh],
        "failures": failures,
        "auth_failed": fatal,
        "storage_state_in": state_in,
        "storage_state_out": state_out,
        "name": spec.get("name", out_dir.name),
    })
    ev.close()
    return {
        "video": video_path,
        "events": str(events_path),
        "duration_wall": session_end,
        "session_start_wall": session_start_wall,
        "failures": failures,
        "auth_failed": fatal,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--steps", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--base-url", default="")
    ap.add_argument("--proxy-port", type=int, default=0)
    a = ap.parse_args()
    spec = json.loads(Path(a.steps).read_text())
    res = run(spec, a.out, a.base_url, a.proxy_port)
    print(json.dumps(res, indent=1))
    if res["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
