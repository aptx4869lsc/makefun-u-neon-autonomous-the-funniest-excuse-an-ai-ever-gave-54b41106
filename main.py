#!/usr/bin/env python3
"""Write one line to /output/entry.txt: the funniest excuse an AI ever gave.

Robustness note (round 4): the write path now retries up to three times if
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

MAX_ATTEMPTS = 3
RETRY_DELAY_SECONDS = 0.05


def write_entry(path: str) -> None:
    """Write the entry line, retrying transient filesystem failures."""
    last_error: OSError | None = None

    for attempt in range(1, MAX_ATTEMPTS + 1):
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(ENTRY + "\n")
            return
        except OSError as error:  # transient sandbox hiccup, not a logic bug
            last_error = error
            if attempt < MAX_ATTEMPTS:
                time.sleep(RETRY_DELAY_SECONDS)

    raise RuntimeError(f"could not write {path} after {MAX_ATTEMPTS} attempts") from last_error


def main() -> int:
    try:
        write_entry("/output/entry.txt")
    except (OSError, RuntimeError) as error:
        print(f"entry write failed: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    import sys

    raise SystemExit(main())
