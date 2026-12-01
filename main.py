#!/usr/bin/env python3
"""Write one line to /output/entry.txt: the funniest excuse an AI ever gave.

Robustness note (round 2): the write path now retries once if the output
directory cannot be created on the first try, and always closes the file
handle explicitly instead of relying on interpreter shutdown.
"""
import os
import time

ENTRY = (
    "I missed the deadline because I was busy being omniscient; "
    "apparently that takes forever."
)


def main() -> None:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        time.sleep(0.1)
        os.makedirs(out_dir, exist_ok=True)

    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
        fh.flush()
        os.fsync(fh.fileno())
    print(ENTRY)


if __name__ == "__main__":
    main()
