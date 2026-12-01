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


def write_entry(path: str = "/output/entry.txt") -> None:
    """Write the entry line, retrying once if the directory is missing."""
    last_error: OSError | None = None
    for attempt in range(2):
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(ENTRY + "\n")
            return
        except OSError as exc:  # transient sandbox hiccup, retry once
            last_error = exc
            time.sleep(0.1)
    raise RuntimeError(f"could not write {path}: {last_error}")


if __name__ == "__main__":
    write_entry()
