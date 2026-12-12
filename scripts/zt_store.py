#!/usr/bin/env python3
"""zt_store - the one artifact store every lane uses.

Backend: the user's connected Google Drive, reached through the `tools` CLI.
Runs in the tools box, where `tools` exists. Every path it takes or prints is a
workspace-box path, because `tools` resolves paths there.

It deliberately never reads the artifact bytes itself: the tools box cannot see
the workspace box's files. Hashing is the verifier's job, in the box where the
bytes live. This module only moves things and reports what the store says.

No credential lives in this file or in any caller. The single source of
credentials is the Google Drive connection the Instinct runtime already holds,
so a fresh box needs nothing restored but this file.

Keys are flat strings; "/" is encoded as "__" in the Drive file name.

    python3 scripts/zt_store.py put    <workspace-path> --key evidence/x.webm
    python3 scripts/zt_store.py get    <key>
    python3 scripts/zt_store.py list   [--prefix evidence/]
    python3 scripts/zt_store.py exists <key>
"""
import argparse, json, subprocess

FOLDER_NAME = "zt-store"


def _run(args):
    p = subprocess.run(["tools"] + args, capture_output=True, text=True)
    if p.returncode != 0:
        raise SystemExit("tools %s failed: %s" % (" ".join(args[:2]), (p.stderr or p.stdout).strip()[:400]))
    try:
        return json.loads(p.stdout)
    except json.JSONDecodeError:
        raise SystemExit("tools %s returned non-JSON: %s" % (" ".join(args[:2]), p.stdout[:400]))


def _folder_id(create=False):
    res = _run(["google-drive", "search", "--query",
                "name = '%s' and mimeType = 'application/vnd.google-apps.folder' and trashed = false" % FOLDER_NAME,
                "--limit", "1", "--json"])
    files = res.get("files") or []
    if files:
        return files[0]["id"]
    if not create:
        return None
    return _run(["google-drive", "create-folder", "--name", FOLDER_NAME, "--json"])["file"]["id"]


def _drive_name(key):
    return key.replace("/", "__")


def _find(key):
    fid = _folder_id()
    if not fid:
        return None
    res = _run(["google-drive", "search", "--query",
                "name = '%s' and '%s' in parents and trashed = false" % (_drive_name(key), fid),
                "--limit", "1", "--json"])
    files = res.get("files") or []
    return files[0] if files else None


def cmd_put(a):
    fid = _folder_id(create=True)
    existing = _find(a.key)
    if existing:
        _run(["google-drive", "trash", "--file-id", existing["id"], "--json"])
    up = _run(["google-drive", "upload", "--file-path", a.local, "--name", _drive_name(a.key),
               "--parent-id", fid, "--json"])["file"]
    print(json.dumps({"key": a.key, "file_id": up["id"], "bytes": up.get("size"),
                      "link": up.get("web_view_link")}, indent=2))


def cmd_get(a):
    hit = _find(a.key)
    if not hit:
        raise SystemExit("key not found: %s" % a.key)
    got = _run(["google-drive", "download", "--file-id", hit["id"], "--json"])
    print(json.dumps({"key": a.key, "path": got["file_path"],
                      "bytes": got.get("byte_size"), "mime_type": got.get("mime_type")}, indent=2))


def cmd_list(a):
    fid = _folder_id()
    keys = []
    if fid:
        res = _run(["google-drive", "search", "--query", "'%s' in parents and trashed = false" % fid,
                    "--limit", "100", "--json"])
        keys = sorted(f["name"].replace("__", "/") for f in res.get("files") or [])
    if a.prefix:
        keys = [k for k in keys if k.startswith(a.prefix)]
    print(json.dumps({"count": len(keys), "keys": keys}, indent=2))


def cmd_exists(a):
    print(json.dumps({"key": a.key, "exists": bool(_find(a.key))}, indent=2))


def main():
    ap = argparse.ArgumentParser(prog="zt_store")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("put"); p.add_argument("local"); p.add_argument("--key", required=True); p.set_defaults(fn=cmd_put)
    g = sub.add_parser("get"); g.add_argument("key"); g.set_defaults(fn=cmd_get)
    l = sub.add_parser("list"); l.add_argument("--prefix"); l.set_defaults(fn=cmd_list)
    e = sub.add_parser("exists"); e.add_argument("key"); e.set_defaults(fn=cmd_exists)
    a = ap.parse_args(); a.fn(a)


if __name__ == "__main__":
    main()
