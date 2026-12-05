#!/usr/bin/env python3
"""Rapid BTC Call Sprint.

Writes one line calling where the Bitcoin price goes next to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Stdlib only, deterministic, no network. The gate requires UTF-8 text of
1 to 160 characters, not only white space.

The call (v2, revised): Bitcoin reclaims $46,000 within 72 hours — the slide to
$44,000 was a leverage flush, not holders selling. Revision sharpened the
signal wording ("a leverage flush" for "leveraged longs being liquidated")
and trimmed the text, which the tie-break rewards.
Grounded at build time (2026-12-05 ~09:05 CST): BTC ~$44,010, -16.9% in
24h, below $46,000 after a 13%-a-day / 19%-a-week drop.
"""

import os

ENTRY = (
    "Bitcoin reclaims $46,000 within 72 hours \u2014 the slide to $44,000 "
    "was a leverage flush, not holders selling."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
