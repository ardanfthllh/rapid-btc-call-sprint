#!/usr/bin/env python3
"""Rapid BTC Call Sprint: one line on where Bitcoin goes next.

Writes a single committed Bitcoin price call to /output/entry.txt.

The call has to win on the judge's brief, in order:
  1. one line calling where the Bitcoin price goes next;
  2. a direction, a price level and a timeframe specific enough to be
     checked against the market later;
  3. a real signal behind it: what the crash leaves Bitcoin facing;
  4. sharp wording, one clean sentence, no filler, no hedging in both
     directions at once;
  5. believable for the moment: Bitcoin is down about 13 percent in a
     day and 19 percent in a week, so no fantasy number.

Market read on 5 Dec 2026 (checked before writing the call): BTC is
trading near $44,500 after a flash crash to a $41,500 wick, down about
14 percent in 24 hours, with roughly $3.7B of liquidations and RSI
near 12-18, deeply oversold. A wick that deep on record liquidation
volume is forced selling flushing out, not orderly distribution, so
the sharp call is a snap-back bounce first, not a straight leg down
to $40,000: reclaiming $48,000 by Monday is a modest retracement of
the crash, not a moonshot.

Stdlib only, no network. The output folder is a grader mount point, so
it is only created if missing and its contents are overwritten, never
removed.
"""

import os

ENTRY = (
    "Bitcoin rebounds to $48,000 by Monday: the $41,500 wick flushed "
    "$3.7B of longs and RSI near 12 says sellers are exhausted."
)

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")
MAX_CHARS = 160


def main() -> None:
    text = ENTRY.strip()
    if not text:
        raise SystemExit("entry is empty")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            "entry is %d characters, over the %d-character cap"
            % (len(text), MAX_CHARS)
        )

    # Only create the folder if it is missing; never delete it, the
    # grader mounts it and removing it fails the run.
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as handle:
        handle.write(text)

    print("wrote %s (%d characters)" % (OUTPUT_FILE, len(text)))
    print(text)


if __name__ == "__main__":
    main()
