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


def write_entry(path):
    """Write the entry line, creating the parent directory if needed."""
    directory = os.path.dirname(path)
    if directory and not os.path.isdir(directory):
        try:
            os.makedirs(directory, exist_ok=True)
        except FileExistsError:
            pass  # another process won the race; the directory is there now

    for attempt in range(3):
        try:
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(ENTRY + "\n")
            return
        except OSError:
            if attempt == 2:
                raise
            time.sleep(0.05 * (attempt + 1))


if __name__ == "__main__":
    write_entry("/output/entry.txt")
