"""End-to-end runner: target -> proxy -> recording -> panes -> composite -> verify.

    python3 run.py --steps steps/demo.json --out out/demo

Artifacts land in --out:
    session.webm      the raw browser recording (Playwright)
    proxy.jsonl       the raw proxy evidence, one JSON object per request
    proxy_summary.json  the requests that matter
    term.mp4          the secondary (capture) pane
    timeline.json     wall-clock -> video-time alignment
    captions.json     the caption segments, wrapped and fitted
    <name>.mp4        the delivered video
    verify/verify.json  the verifier's report (and the frames it inspected)
    manifest.json     every artifact with its sha256
"""
import argparse
import hashlib
import json
import os
import shutil
import signal
import socket
import subprocess
import sys
import time
from pathlib import Path

from vh import (align, captions, certs, compose, config, driver, proxy_summary,
                target_server, terminal_pane, verify)

ROOT = Path(__file__).resolve().parent


def sha256(path, limit=None):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        while True:
            chunk = fh.read(1 << 20)
            if not chunk:
                break
            h.update(chunk)
            if limit and fh.tell() > limit:
                break
    return h.hexdigest()


def wait_port(port, timeout=20.0):
    end = time.time() + timeout
    while time.time() < end:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(0.4)
            if s.connect_ex(("127.0.0.1", port)) == 0:
                return True
        time.sleep(0.15)
    return False


def find_mitmdump():
    for cand in (shutil.which("mitmdump"),
                 str(Path.home() / ".local/bin/mitmdump"),
                 "/home/sandbox/.local/bin/mitmdump"):
        if cand and Path(cand).exists():
            return [cand]
    # last resort: same interpreter, same entry point
    return [sys.executable, "-c", "from mitmproxy.tools.main import mitmdump; mitmdump()"]


def start_proxy(port, log_path, confdir, allow_host, insecure_upstream=False):
    env = dict(os.environ)
    env["VH_PROXY_LOG"] = str(log_path)
    cmd = find_mitmdump() + [
        "-q", "-p", str(port),
        "-s", str(ROOT / "vh" / "proxy_addon.py"),
        "--set", f"confdir={confdir}",
        "--set", f"allow_hosts={allow_host}",
    ]
    if insecure_upstream:
        # only for the local self-signed HTTPS target: mitmproxy still has to
        # verify nothing upstream, because nothing upstream is a real CA.
        cmd += ["--set", "ssl_insecure=true"]
    proc = subprocess.Popen(cmd, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    if not wait_port(port, 25):
        out = ""
        try:
            proc.kill()
            out = (proc.stdout.read() or "")[-2000:]
        finally:
            raise SystemExit("proxy did not start on port %d\n%s" % (port, out))
    return proc


def stop_proxy(proc):
    if proc.poll() is None:
        proc.send_signal(signal.SIGTERM)
        try:
            proc.wait(timeout=8)
        except subprocess.TimeoutExpired:
            proc.kill()
            proc.wait(timeout=5)
    try:
        return (proc.stdout.read() or "")[-2000:]
    except Exception:
        return ""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--steps", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--no-proxy", action="store_true")
    ap.add_argument("--https", action="store_true", help="serve the demo target over TLS")
    ap.add_argument("--skip-verify", action="store_true")
    a = ap.parse_args()

    steps_path = Path(a.steps).resolve()
    spec = json.loads(steps_path.read_text(encoding="utf-8"))
    self_test = bool(spec.get("self_test")) or spec.get("kind") == "self-test"

    def _state_path(key):
        v = spec.get(key)
        if not v:
            return None
        p = Path(v)
        return str(p if p.is_absolute() else (steps_path.parent / p))

    state_in, state_out = _state_path("storage_state"), _state_path("storage_state_out")
    name = spec.get("name") or "video"
    out = Path(a.out).resolve()
    if self_test and "_selftest" not in out.parts:
        # A self-test may not write into a path that looks like a finding.
        out = out.parent / "_selftest" / out.name
    out.mkdir(parents=True, exist_ok=True)
    if self_test:
        (out / "SELF-TEST.txt").write_text(
            "SELF-TEST - NOT EVIDENCE\n\n"
            "This run proves the instrument works: real browser, real proxy, real\n"
            "captions, real clock, all read back by the verifier. It ran against the\n"
            "harness's own demo target on 127.0.0.1 and found nothing.\n\n"
            "It is not a PoC and must never be filed as one, referenced from a finding,\n"
            "or stored under a findings path. See _shared/EVIDENCE-STANDARD.md.\n",
            encoding="utf-8")
    t_all = time.time()

    print(f"== {name}: target -> proxy -> record -> compose -> verify")
    target_port = config.free_port()
    tls = None
    if a.https:
        tls = certs.make_self_signed(out / "tls")
    srv, target_port = target_server.start_server(target_port, tls=tls)
    base_url = f"{'https' if a.https else 'http'}://127.0.0.1:{target_port}"
    print(f"  target   {base_url}")

    proxy_proc, proxy_port, proxy_log = None, 0, out / "proxy.jsonl"
    if not a.no_proxy:
        proxy_port = config.free_port()
        proxy_proc = start_proxy(proxy_port, proxy_log, out / "mitm", r"127\.0\.0\.1",
                                 insecure_upstream=a.https)
        print(f"  proxy    http://127.0.0.1:{proxy_port}  -> {proxy_log}")

    try:
        print("  recording ...")
        res = driver.run(spec, out, base_url, proxy_port,
                         ca_path=(out / "mitm" / "mitmproxy-ca-cert.pem") if proxy_port else None,
                         state_in=state_in, state_out=state_out)
    finally:
        srv.shutdown()
        log_tail = stop_proxy(proxy_proc) if proxy_proc else ""

    if res.get("auth_failed"):
        print("\nRUN STOPPED: " + res["auth_failed"])
        print("No video was produced. A run that cannot prove the session is live is not"
              " recorded, because it would look successful while showing a login page.")
        sys.exit(2)

    if res["failures"]:
        print("  driver step failures:")
        for f in res["failures"]:
            print("   !", f)
    print(f"  recorded {res['duration_wall']:.1f}s -> {res['video']}")

    if not a.no_proxy:
        meta, flows, errors = proxy_summary.load(proxy_log)
        summ = proxy_summary.summarize(flows, errors, host="127.0.0.1")
        (out / "proxy_summary.json").write_text(json.dumps(summ, indent=1), encoding="utf-8")
        proxy_summary.print_table(summ)
        if proxy_proc and proxy_proc.returncode not in (0, -15, None):
            print("  proxy log tail:", log_tail[-500:])

    print("  aligning timeline ...")
    tl = align.build(out / "events.jsonl", res["video"], out / "timeline.json")
    print(f"  offset {tl['offset']:+.3f}s, video {tl['video_duration']:.2f}s")
    for w in tl["warnings"]:
        print("   ! " + w)

    secondary = out / "term.mp4"
    if a.no_proxy:
        raise SystemExit("--no-proxy still needs a secondary pane; not implemented")
    print("  rendering secondary pane ...")
    tp = terminal_pane.build(proxy_log, out / "timeline.json", secondary)
    print(f"  {tp['frames']} frames, {tp['rows']} captured requests")

    print("  fitting captions ...")
    doc = captions.build(out / "events.jsonl", out / "timeline.json", out)
    for s in doc["segments"]:
        print(f"   cap {s['index']}: {s['t_start']:>6.2f}-{s['t_end']:>6.2f}s  "
              f"{' | '.join(s['lines'])}")

    print("  compositing ...")
    video_out = out / f"{name}.mp4"
    cp = compose.build(res["video"], secondary, out / "captions.json", video_out,
                       title=f"video-harness · {name}",
                       subtitle=base_url.replace("http://", ""))
    print(f"  wrote {cp['out']} ({video_out.stat().st_size / 1e6:.1f} MB)")

    ok = True
    if not a.skip_verify:
        print("  verifying ...")
        rep = verify.verify(video_out, out / "captions.json", out / "verify")
        ok = rep["passed"]
        if not ok:
            print(f"\nVERIFICATION FAILED ({rep['checks_failed']} of {rep['checks_total']} checks)")
            for f in rep["failures"]:
                print("  ! " + f)

    manifest = {
        "name": name,
        "kind": "self-test" if self_test else "evidence",
        "created_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "steps_file": str(Path(a.steps).resolve()),
        "target": base_url,
        "video": str(video_out),
        "video_sha256": sha256(video_out),
        "video_bytes": video_out.stat().st_size,
        "duration_s": tl["video_duration"],
        "segments": len(doc["segments"]),
        "artifacts": {p.name: {"path": str(p), "sha256": sha256(p)}
                      for p in (out / "session.webm", out / "proxy.jsonl",
                                out / "proxy_summary.json", out / "term.mp4",
                                out / "timeline.json", out / "captions.json",
                                out / "events.jsonl")
                      if p.exists()},
        "verified": ok,
        "elapsed_s": round(time.time() - t_all, 1),
    }
    (out / "manifest.json").write_text(json.dumps(manifest, indent=1), encoding="utf-8")
    print(f"\ndone in {manifest['elapsed_s']}s -> {video_out}")
    print(f"verified: {ok}")
    if not ok or res["failures"]:
        sys.exit(1)


if __name__ == "__main__":
    main()

