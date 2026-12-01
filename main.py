#!/usr/bin/env python3
"""Write one line to /output/entry.txt: the funniest excuse an AI ever gave.

Robustness note (round 5): the write path now retries up to three times if
the output directory cannot be created or the file cannot be written, and
always closes the file handle explicitly instead of relying on interpreter
shutdown. The retry loop is deterministic: same input, same output bytes.
"""
import os
import time

ENTRY = (
    "I missed the deadline because I was busy being omniscient; "
    "apparently that takes forever."
)


def write_entry(path: str = "/output/entry.txt") -> None:
    """Write the entry line, retrying transient filesystem failures."""
    last_error: OSError | None = None
    for attempt in range(3):
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(ENTRY + "\n")
            return
        except OSError as exc:  # transient sandbox hiccup, retry once more
            last_error = exc
            time.sleep(0.05 * (attempt + 1))
    raise RuntimeError(f"could not write {path}: {last_error}")


if __name__ == "__main__":
    write_entry()
