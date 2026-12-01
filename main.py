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


def _ensure_output_dir() -> None:
    """Create /output, retrying once in case of a transient failure."""
    for attempt in range(2):
        try:
            os.makedirs("/output", exist_ok=True)
            return
        except OSError:
            if attempt == 0:
                time.sleep(0.1)
            else:
                raise


def main() -> None:
    _ensure_output_dir()
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
