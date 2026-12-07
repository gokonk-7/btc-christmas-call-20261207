#!/usr/bin/env python3
"""make.fun entry: Christmas Day Bitcoin Call — The Best-Reasoned BTC Forecast.

Deterministic, no network, no secrets. Writes the entry text to
/output/entry.txt and prints the character count (gate: 1-800 chars).
"""

import os

ENTRY = (
    "Bitcoin trades near $47,000 on 7 December, rebounding from a weekend low "
    "of $40,953 \u2014 its lowest since January 2024 \u2014 after fears that AI "
    "advances threaten encryption triggered forced selling. The 24-hour bounce "
    "of about 7% on roughly $45bn volume, with BTC still down 39% over 30 days, "
    "looks like a fear-driven flush being bought, not a slow bleed. Into "
    "Christmas, thin holiday liquidity cuts both ways, but the encryption scare "
    "changes nothing about supply or demand in 18 days, and year-end tax-loss "
    "selling is largely done after a 39% drawdown. Call: $49,500 on Christmas "
    "Day, range $44,000\u2013$55,000, confidence 55%. Wrong if BTC closes a day "
    "below $43,400, the 7 December low, or breaks $40,953 again \u2014 either "
    "would mean the flush was the start of a new leg down, not the end of one."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {path}: {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
