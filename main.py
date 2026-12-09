"""One-line entry for the make.fun bounty
"SOL Tomorrow: The Sharpest One-Line Call".

Writes a single exact SOL/USD price call for December 10, 2026,
plus the single catalyst behind it, to /output/entry.txt.

Deterministic, standard library only, no network access.
The entry line is 151 characters, within the 1-160 gate.
Price anchor: $55.27 is SOL's 7-day low (AltVerdict, Dec 9); $57.82 is the
published daily support it breaks on a hot core-CPI print.
"""

import os

ENTRY = "SOL closes December 10 at $55.27: core CPI re-accelerates to 3.0% year over year, traders price a January hike, and SOL breaks $57.82 to its 7-day low."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
