#!/usr/bin/env python3
"""Minimal reusable Tikin POST REST API client with bounded retry on HTTP 429/5xx."""

from __future__ import annotations

import json
import os
import sys
import time
import urllib.error
import urllib.request


class TikinClient:
    def __init__(self, api_key: str, base_url: str = "https://console.tikin.net") -> None:
        self.api_key = api_key.strip()
        self.base_url = base_url.rstrip("/")

    def call(self, endpoint: str, body: dict | list | None = None, *, retries: int = 2) -> dict:
        path = endpoint if endpoint.startswith("/api/v1/") else f"/api/v1/{endpoint.lstrip('/')}"
        raw = json.dumps({} if body is None else body, ensure_ascii=False).encode("utf-8")
        last_err: Exception | None = None
        for attempt in range(retries + 1):
            req = urllib.request.Request(
                f"{self.base_url}{path}",
                data=raw,
                method="POST",
                headers={
                    "Authorization": f"Bearer {self.api_key}",
                    "Content-Type": "application/json",
                },
            )
            try:
                with urllib.request.urlopen(req, timeout=45) as resp:
                    return json.loads(resp.read().decode("utf-8"))
            except urllib.error.HTTPError as exc:
                err_body = exc.read().decode("utf-8", errors="replace")
                if exc.code in (429, 500, 502, 503, 504) and attempt < retries:
                    time.sleep(2 * (attempt + 1))
                    last_err = RuntimeError(f"HTTP {exc.code}: {err_body}")
                    continue
                raise RuntimeError(f"HTTP {exc.code} on {path}: {err_body}") from None
        raise last_err or RuntimeError(f"Failed calling {path}")


def main() -> int:
    api_key = os.environ.get("TIKIN_API_KEY", "").strip()
    if not api_key:
        print("Set TIKIN_API_KEY before running this script.", file=sys.stderr)
        return 1
    if len(sys.argv) < 3:
        print("Usage: python multi_platform_client.py <endpoint> '<json_body>'", file=sys.stderr)
        print('Example: python multi_platform_client.py tiktok/app/v3/fetch_one_video '{"aweme_id":"7372484719365098283"}'', file=sys.stderr)
        return 1

    endpoint = sys.argv[1]
    body = json.loads(sys.argv[2])
    client = TikinClient(api_key)
    result = client.call(endpoint, body)
    print(json.dumps(result, ensure_ascii=False, indent=2)[:2000])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
