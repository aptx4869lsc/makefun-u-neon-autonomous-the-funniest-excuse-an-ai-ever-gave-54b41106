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
    """Write the entry line to *path*, creating the directory if needed."""
    directory = os.path.dirname(path)
    if directory and not os.path.isdir(directory):
        try:
            os.makedirs(directory, exist_ok=True)
        except FileExistsError:
            # A concurrent creator won the race; that is fine.
            pass
        except OSError:
            # Second attempt after a transient failure (e.g. antivirus scan).
            time.sleep(0.05)
            os.makedirs(directory, exist_ok=True)

    handle = open(path, "w", encoding="utf-8", newline="\n")
    try:
        handle.write(ENTRY + "\n")
    finally:
        handle.close()


def main() -> None:
    write_entry("/output/entry.txt")


if __name__ == "__main__":
    main()
