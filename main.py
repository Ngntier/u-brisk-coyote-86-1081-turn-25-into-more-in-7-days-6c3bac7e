"""Turn $25 into more in 7 days: one line.

The entry line is a plain string constant below. It is written verbatim
to <MAKEFUN_OUTPUT_DIR>/entry.txt when this program runs.
"""

import os

LINE = (
    # The $25 split: $15 buys the reusable kit (bucket, sponge, shampoo),
    # $10 buys 100 flyers; the kit is reused, so every wash after the
    # first is nearly pure margin — 10 washes at $15 is $150 gross.
    "Day 1: spend $25 \u2014 $15 bucket, sponge and shampoo, "
    "$10 on 100 flyers \u2014 then offer $15 car washes door-to-door; "
    "10 washes in 7 days is $150, so $125 profit; "
    "if no taker by day 2, cut to $10 and wash one neighbour's "
    "car free for referrals."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
