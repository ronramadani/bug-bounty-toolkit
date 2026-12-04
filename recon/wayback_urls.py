#!/usr/bin/env python3
"""Fetch historical URLs for a domain from the Wayback CDX API."""

from __future__ import annotations

import argparse
import json
import sys
import urllib.parse
import urllib.request


CDX = "https://web.archive.org/cdx/search/cdx"


def fetch_urls(domain: str, limit: int) -> list[str]:
    params = urllib.parse.urlencode(
        {
            "url": f"*.{domain}/*",
            "output": "json",
            "fl": "original",
            "collapse": "urlkey",
            "limit": str(limit),
        }
    )
    req = urllib.request.Request(
        f"{CDX}?{params}",
        headers={"User-Agent": "bug-bounty-toolkit/wayback-urls"},
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        rows = json.loads(resp.read().decode("utf-8", errors="replace"))
    if not rows:
        return []
    # First row is header when present.
    start = 1 if rows and rows[0] and rows[0][0] == "original" else 0
    return sorted({row[0] for row in rows[start:] if row})


def main() -> int:
    parser = argparse.ArgumentParser(description="Pull Wayback URLs for a domain")
    parser.add_argument("domain", help="Root domain, e.g. example.com")
    parser.add_argument("-l", "--limit", type=int, default=500)
    args = parser.parse_args()

    try:
        urls = fetch_urls(args.domain, args.limit)
    except Exception as exc:  # noqa: BLE001
        print(f"error: {exc}", file=sys.stderr)
        return 1

    for url in urls:
        print(url)
    print(f"[*] {len(urls)} urls", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
