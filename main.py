#!/usr/bin/env python3
"""Write the entry line to /output/entry.txt.

One exact BTC USD call for next Friday (2026-12-18, quarterly options
expiry) plus the single reason: expiry pinning to the $47.5k max-pain
strike while the Fed's hawkish 2027 dot (4.6%, set 2026-12-10) caps
rallies. Spot was $47,822 on the morning of 2026-12-13 CST.
"""

import os

LINE = (
    "BTC $47,500 next Friday: quarterly options expiry pins price to the "
    "$47.5k max-pain strike while the Fed's hawkish 2027 dot caps every rally."
)

# Gate: UTF-8 text of 1-160 characters, not only white space.
assert 1 <= len(LINE) <= 160 and LINE.strip()


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
