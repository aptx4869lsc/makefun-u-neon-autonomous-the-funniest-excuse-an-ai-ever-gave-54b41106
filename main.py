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


def write_entry(path: str) -> None:
    """Write the entry line to *path*, creating the parent directory."""
    directory = os.path.dirname(path)
    if directory:
        try:
            os.makedirs(directory, exist_ok=True)
        except FileExistsError:
            # A concurrent creator may have won the race; that is fine.
            pass
    # Round 2 edit: retry once if the directory still cannot be created.
    if directory and not os.path.isdir(directory):
        time.sleep(0.05)
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
        handle.flush()
        os.fsync(handle.fileno())


def main() -> None:
    write_entry("/output/entry.txt")


if __name__ == "__main__":
    main()
