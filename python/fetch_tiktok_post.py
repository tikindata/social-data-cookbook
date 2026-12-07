#!/usr/bin/env python3
"""Fetch structured TikTok video metadata using Tikin's unified POST REST API."""

from __future__ import annotations

import json
import os
import sys
import urllib.error
import urllib.request


API_BASE = "https://console.tikin.net"


def main() -> int:
    api_key = os.environ.get("TIKIN_API_KEY", "").strip()
    if not api_key:
        print("Set TIKIN_API_KEY before running this script.", file=sys.stderr)
        return 1

    aweme_id = sys.argv[1].strip() if len(sys.argv) > 1 else "7372484719365098283"
    payload = json.dumps({"aweme_id": aweme_id}).encode("utf-8")
    req = urllib.request.Request(
        f"{API_BASE}/api/v1/tiktok/app/v3/fetch_one_video",
        data=payload,
        method="POST",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        print(json.dumps(data, ensure_ascii=False, indent=2)[:2000])
        return 0
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")
        print(f"HTTP {exc.code}: {body}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
