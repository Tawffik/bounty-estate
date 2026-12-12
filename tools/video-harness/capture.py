#!/usr/bin/env python3
"""video-harness capture: drive a page with Playwright, record video,
capture a mitmproxy flow log beside it, and write a manifest."""
import argparse, json, os, shutil, socket, subprocess, sys, time
from pathlib import Path
from playwright.sync_api import sync_playwright

CHROME_ARGS = ["--no-sandbox", "--disable-dev-shm-usage", "--disable-gpu",
               "--disable-software-rasterizer", "--js-flags=--max-old-space-size=384"]

def free_port():
    s = socket.socket(); s.bind(("127.0.0.1", 0)); p = s.getsockname()[1]; s.close(); return p

def wait_port(port, timeout=25):
    t0 = time.time()
    while time.time() - t0 < timeout:
        with socket.socket() as s:
            s.settimeout(0.4)
            if s.connect_ex(("127.0.0.1", port)) == 0:
                return True
        time.sleep(0.25)
    return False

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--url", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--seconds", type=float, default=6.0)
    ap.add_argument("--width", type=int, default=1280)
    ap.add_argument("--height", type=int, default=800)
    args = ap.parse_args()

    out = Path(args.out).resolve(); out.mkdir(parents=True, exist_ok=True)
    (out / "video").mkdir(exist_ok=True)
    flows = out / "flows.mitm"
    mport = free_port()
    mlog = open(out / "mitmproxy.log", "w")
    mitm = subprocess.Popen(
        [str(Path(sys.executable).with_name("mitmdump")), "-q", "-p", str(mport),
         "--set", "confdir=" + str(out / "mitm-conf"),
         "--set", "save_stream_file=" + str(flows),
         "--set", "connection_strategy=lazy", "--set", "stream_large_bodies=10m"],
        stdout=mlog, stderr=subprocess.STDOUT)
    manifest = {"url": args.url, "started_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
                "mitm_port": mport, "artifacts": {}, "steps": []}
    ok = False
    try:
        if not wait_port(mport):
            raise RuntimeError("mitmdump did not open port %d" % mport)
        manifest["steps"].append("mitmdump listening")
        with sync_playwright() as p:
            browser = p.chromium.launch(channel="chrome", headless=True, args=CHROME_ARGS,
                                        proxy={"server": "http://127.0.0.1:%d" % mport})
            manifest["steps"].append("chrome launched %s" % browser.version)
            ctx = browser.new_context(ignore_https_errors=True,
                                      viewport={"width": args.width, "height": args.height},
                                      record_video_dir=str(out / "video"),
                                      record_video_size={"width": args.width, "height": args.height})
            page = ctx.new_page()
            page.goto(args.url, wait_until="domcontentloaded", timeout=45000)
            manifest["steps"].append("navigated")
            manifest["title"] = page.title()
            page.screenshot(path=str(out / "frame-0.png"))
            t0 = time.time()
            while time.time() - t0 < args.seconds:
                page.mouse.move(200 + (time.time() - t0) * 60, 300)
                page.wait_for_timeout(250)
            page.screenshot(path=str(out / "frame-1.png"), full_page=True)
            manifest["steps"].append("screenshots taken")
            vid = page.video
            ctx.close()
            if vid:
                vpath = out / "video" / "capture.webm"
                vid.save_as(str(vpath))
                manifest["artifacts"]["video"] = str(vpath)
            browser.close()
        ok = True
    except Exception as e:
        manifest["error"] = "%s: %s" % (type(e).__name__, e)
    finally:
        mitm.terminate()
        try: mitm.wait(timeout=15)
        except Exception: mitm.kill()
        mlog.close()
    manifest["finished_at"] = time.strftime("%Y-%m-%dT%H:%M:%S%z")
    manifest["artifacts"]["flows"] = str(flows)
    manifest["ok"] = ok
    (out / "manifest.json").write_text(json.dumps(manifest, indent=2))
    print(json.dumps(manifest, indent=2))
    return 0 if ok else 1

if __name__ == "__main__":
    sys.exit(main())
