#!/usr/bin/env python3
"""Compare response headers between two URLs (useful for staging vs prod)."""

from __future__ import annotations

import argparse
import sys
import urllib.request


INTERESTING = {
    "server",
    "x-powered-by",
    "content-security-policy",
    "strict-transport-security",
    "x-frame-options",
    "x-content-type-options",
    "access-control-allow-origin",
    "set-cookie",
}


def headers_for(url: str, timeout: float) -> dict[str, str]:
    req = urllib.request.Request(url, method="GET", headers={"User-Agent": "bug-bounty-toolkit/header-diff"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return {k.lower(): v for k, v in resp.headers.items()}


def main() -> int:
    parser = argparse.ArgumentParser(description="Diff interesting HTTP headers")
    parser.add_argument("left")
    parser.add_argument("right")
    parser.add_argument("--timeout", type=float, default=10.0)
    parser.add_argument("--all", action="store_true", help="Diff every header, not just the shortlist")
    args = parser.parse_args()

    try:
        a = headers_for(args.left, args.timeout)
        b = headers_for(args.right, args.timeout)
    except Exception as exc:  # noqa: BLE001
        print(f"error: {exc}", file=sys.stderr)
        return 1

    keys = sorted(set(a) | set(b))
    if not args.all:
        keys = [k for k in keys if k in INTERESTING]

    changed = 0
    for key in keys:
        left = a.get(key, "-")
        right = b.get(key, "-")
        if left != right:
            changed += 1
            print(f"{key}:")
            print(f"  < {left}")
            print(f"  > {right}")
    print(f"[*] {changed} differing headers", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
