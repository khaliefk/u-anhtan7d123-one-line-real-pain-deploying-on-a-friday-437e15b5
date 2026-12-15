"""Write the Friday-deploy one-liner to /output/entry.txt.

Gate: UTF-8 text, 1 to 140 characters, not only whitespace, one line.
Falls back to output/entry.txt when /output is not writable (local runs).
"""

import os
import sys

ENTRY = "I deployed Friday 5pm my time, Saturday 2am production time, and somehow got paged in both weekends."


def validate(text: str) -> None:
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")  # raises if not encodable as UTF-8


def write_entry(text: str) -> str:
    for path in ("/output/entry.txt", os.path.join("output", "entry.txt")):
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(text)
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or output/")


def main() -> int:
    validate(ENTRY)
    path = write_entry(ENTRY)
    print(f"{path}: {len(ENTRY)} chars")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
