"""Bitcoin Price Tomorrow: One Number, One Reason.

Writes a single Bitcoin price call for the Binance BTC/USDT daily close
at 00:00 UTC on Dec 7, 2026 to /output/entry.txt (or $OUTPUT_DIR).

Ground truth at build time (Dec 5, 17:15 UTC): BTC $43,115, down sharply
on the day in a market-wide selloff. The call below is a genuine
one-sided view: after the flush, sellers are exhausted and shorts cover.
"""

import os
import sys

# One exact price, one sentence of reasoning. No ranges, no second price.
CALL_TEXT = (
    "Bitcoin closes at $44,300 on Dec 7. "
    "The 15% selloff's liquidation cascade printed a capitulation wick "
    "and flipped perpetual funding deeply negative, so forced "
    "short-covering into the close drives the bounce off the day's low."
)


def main() -> int:
    output_dir = os.environ.get("OUTPUT_DIR") or "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
    except OSError:
        output_dir = "./output"
        os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(CALL_TEXT)
    print(f"Wrote {len(CALL_TEXT)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
