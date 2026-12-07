#!/usr/bin/env python3
"""Christmas Day Bitcoin Call entry.

Writes one tight English Bitcoin analysis ending in a concrete
Christmas Day 2026 price call to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR if set, else /output). Standard library only,
no network, fully deterministic.
"""

import os
import sys

# The analysis. Kept under the 800-character gate with room to spare.
# Structure follows the judge brief: where BTC stands, the drivers
# that matter with figures and dates, one headline call with a range
# and stated confidence, then what would prove the call wrong.
ENTRY_TEXT = (
    "Bitcoin trades near $46,500 on 7 December, up 8% today but down "
    "23% on the week after flushing to $40,800. That washout is the "
    "setup. Perp funding has reset from crowded-long to near neutral, "
    "so the leverage that amplified the fall is gone. Spot ETFs have "
    "been the marginal buyer all year, and modest net inflows absorb "
    "the roughly 450 BTC a day miners now issue since the April 2024 "
    "halving cut the subsidy to 3.125 BTC per block. Exchange "
    "balances sit near multi-year lows, about 2.3M BTC by most "
    "estimates, so little spot hangs overhead if buyers return. The "
    "risk is thin year-end liquidity and a hawkish Fed surprise. "
    "Call: BTC $52,000 on Christmas Day, range $47,000-$58,000, 55% "
    "confidence. Wrong if BTC closes below $40,800 or ETF outflows "
    "run three straight days."
)

MAX_CHARS = 800


def output_dir() -> str:
    """Return the directory the harness expects entry.txt in."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main() -> int:
    text = ENTRY_TEXT.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        print(f"entry text is {len(text)} chars, outside 1-{MAX_CHARS}",
              file=sys.stderr)
        return 1
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    print(f"wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
