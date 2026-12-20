#!/usr/bin/env python3
"""Entry for the make.fun bounty 'What the Fridge Grumbles at 2 AM'.

Writes one fridge complaint, at most 139 characters, to entry.txt
in the output directory.
"""
import os

LINE = (
    "Nine months I've hidden your 'good cheese' behind the pickles; "
    "at 2 AM I'm not a fridge, I'm witness protection with a light bulb."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
