"""
soul.orbits — publish a Reel to Instagram via Meta Graph API.

Usage:
    python publish_reel.py <video_url> <caption_file.txt>

video_url must be a publicly fetchable URL (mp4, <1GB).
caption_file is a plain text file with the IG caption.

Required env:
    META_ACCESS_TOKEN
    IG_USER_ID
"""
from __future__ import annotations

import os
import sys
import time
import json
import urllib.request
import urllib.parse
from pathlib import Path
from datetime import datetime, timezone

GRAPH = "https://graph.facebook.com/v21.0"
LOG = Path(__file__).resolve().parent / "publish_log.jsonl"


def env(k: str) -> str:
    v = os.environ.get(k)
    if not v:
        raise SystemExit(f"missing env var: {k}")
    return v


def http_post(path: str, params: dict) -> dict:
    url = f"{GRAPH}/{path.lstrip('/')}"
    data = urllib.parse.urlencode(params).encode()
    req = urllib.request.Request(url, data=data, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.loads(r.read())
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"HTTP {e.code} POST {path}: {e.read().decode(errors='replace')}") from None


def http_get(path: str, params: dict) -> dict:
    url = f"{GRAPH}/{path.lstrip('/')}?{urllib.parse.urlencode(params)}"
    try:
        with urllib.request.urlopen(url, timeout=60) as r:
            return json.loads(r.read())
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"HTTP {e.code} GET {path}: {e.read().decode(errors='replace')}") from None


def wait_for_container(creation_id: str, token: str, max_wait_s: int = 600) -> None:
    """Reels containers take longer than images — up to 5min."""
    deadline = time.time() + max_wait_s
    while time.time() < deadline:
        info = http_get(creation_id, {"fields": "status_code,status", "access_token": token})
        s = info.get("status_code")
        if s == "FINISHED":
            return
        if s == "ERROR":
            raise RuntimeError(f"container {creation_id} ERROR: {info}")
        time.sleep(5)
    raise TimeoutError(f"container {creation_id} not ready in {max_wait_s}s")


def publish_reel(video_url: str, caption: str, ig_user_id: str, token: str, share_to_feed: bool = True) -> dict:
    print(f"[1/3] creating container...", flush=True)
    res = http_post(
        f"{ig_user_id}/media",
        {
            "media_type": "REELS",
            "video_url": video_url,
            "caption": caption,
            "share_to_feed": "true" if share_to_feed else "false",
            "access_token": token,
        },
    )
    cid = res["id"]
    print(f"      creation_id={cid}", flush=True)

    print(f"[2/3] waiting for container to finish...", flush=True)
    wait_for_container(cid, token)

    print(f"[3/3] publishing...", flush=True)
    pub = http_post(
        f"{ig_user_id}/media_publish",
        {"creation_id": cid, "access_token": token},
    )
    return {"type": "reel", "creation_id": cid, "media_id": pub["id"], "video_url": video_url}


def log_publish(entry: dict) -> None:
    entry["ts"] = datetime.now(timezone.utc).isoformat()
    with LOG.open("a", encoding="utf-8") as f:
        f.write(json.dumps(entry) + "\n")


def main():
    if len(sys.argv) < 3:
        print("Usage: publish_reel.py <video_url> <caption_file.txt>", file=sys.stderr)
        sys.exit(1)
    video_url = sys.argv[1]
    caption = Path(sys.argv[2]).read_text(encoding="utf-8").strip()
    token = env("META_ACCESS_TOKEN")
    ig_user_id = env("IG_USER_ID")
    result = publish_reel(video_url, caption, ig_user_id, token)
    result["caption_file"] = sys.argv[2]
    log_publish(result)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
