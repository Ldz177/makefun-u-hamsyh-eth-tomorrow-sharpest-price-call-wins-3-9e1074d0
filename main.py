#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins $3.

Writes one short ETH forecast for tomorrow (Sunday 2026-12-07) to
$OUTPUT_DIR/entry.txt (default /output/entry.txt).

Deterministic, stdlib only, no network, no randomness.
"""

import os

ENTRY = (
    "ETH falls to $1,250-$1,280 tomorrow. It just lost $1,550, support "
    "since mid-2023, and this is a buyer strike, not a dip: "
    "spot ETFs have bled 14 straight sessions, $957M out since Nov 16, with "
    "$70M more leaving Friday. The flush did not clear the longs - OKX's "
    "long/short ratio is still 4.16 and funding is still positive on "
    "Hyperliquid, so the crowd is leaning the wrong way after $415M of longs "
    "were liquidated in 24 hours. Sunday brings no ETF bid and no macro "
    "data, only a Dec 9 Fed hike priced near 95%. Wrong if ETH closes the "
    "day back above $1,500."
)


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
