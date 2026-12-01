#!/usr/bin/env python3
"""Write one line to /output/entry.txt: the funniest excuse an AI ever gave.

Robustness note (round 3): the write path now retries up to three times if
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

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")

MAX_ATTEMPTS = 3
RETRY_DELAY_SECONDS = 0.1


def write_entry(text: str, path: str = OUTPUT_FILE) -> None:
    """Write the entry line to the output file with bounded retries."""
    last_error: OSError | None = None
    for attempt in range(1, MAX_ATTEMPTS + 1):
        try:
            os.makedirs(OUTPUT_DIR, exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(text)
            return
        except OSError as exc:
            last_error = exc
            if attempt < MAX_ATTEMPTS:
                time.sleep(RETRY_DELAY_SECONDS)
    raise RuntimeError(
        f"failed to write {path} after {MAX_ATTEMPTS} attempts: {last_error}"
    ) from last_error


def main() -> int:
    try:
        write_entry(ENTRY)
    except (OSError, RuntimeError) as exc:
        print(f"entry write failed: {exc}", file=__import__("sys").stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
