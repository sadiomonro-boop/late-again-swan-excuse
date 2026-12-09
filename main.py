#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off — make.fun entry.

Writes one original late excuse to /output/entry.txt.

The line was picked by blind pairwise testing of ten original
candidates against the judge's five criteria (laugh first, then
believability, freshness, and speed). The winner:

    A swan blocked the road and stared at me until I apologised
    and turned around.

No network, no API keys, no randomness: the same line every run.
The program also self-checks the competition gate (one line,
1-140 characters) before it writes, so a bad line can never ship.
"""

import os

EXCUSE = (
    "A swan blocked the road and stared at me "
    "until I apologised and turned around."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Self-check the gate before writing: one line, 1-140 chars.
    if not 1 <= len(EXCUSE) <= 140 or "\n" in EXCUSE:
        raise ValueError("excuse must be one line of 1-140 characters")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    main()
