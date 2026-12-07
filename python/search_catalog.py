#!/usr/bin/env python3
"""Search Tikin's public capability & pricing catalog (Python 3 stdlib, no API key needed).

Usage:
  python search_catalog.py tiktok comment 0.01
"""

from __future__ import annotations

import json
import sys
import urllib.request


CATALOG_URL = "https://tikin.net/catalog/index.json"


def main() -> int:
    platform = sys.argv[1].strip().lower() if len(sys.argv) > 1 else "tiktok"
    keyword = sys.argv[2].strip().lower() if len(sys.argv) > 2 else ""
    max_price = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0

    req = urllib.request.Request(CATALOG_URL, headers={"User-Agent": "tikin-cookbook/1.0"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        catalog = json.loads(resp.read().decode("utf-8"))

    matches = []
    for ep in catalog.get("endpoints", []):
        if platform and platform != "all" and ep.get("p") != platform:
            continue
        if float(ep.get("c", 0)) > max_price:
            continue
        haystack = f"{ep.get('id', '')} {ep.get('s', '')} {ep.get('sz', '')}".lower()
        if keyword and keyword not in haystack:
            continue
        matches.append(ep)

    print(f"Matched {len(matches)} endpoint(s) (showing up to 20):")
    for ep in matches[:20]:
        price = "Free" if float(ep.get("c", 0)) == 0 else f"${ep['c']}"
        print(f"- POST {ep['e']} ({price}) | req={ep.get('req', [])} | {ep.get('s', '')}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
