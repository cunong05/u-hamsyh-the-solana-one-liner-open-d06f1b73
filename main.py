#!/usr/bin/env python3
"""The Solana One-Liner Open — make.fun bounty u-hamsyh-the-solana-one-liner-open-d06f1b73.

Writes one line of copy pitching Solana to someone who has never used
the network, to /output/entry.txt.

The sealed gate requires UTF-8 text of 1 to 200 characters, not only
whitespace.
"""

import os
import sys

ENTRY = (
    "Solana: send money anywhere in under a second for less than a cent "
    "\u2014 no banks, no waiting, no PhD in gas fees required."
)

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")

MIN_CHARS = 1
MAX_CHARS = 200


def validate(text: str) -> None:
    """Fail loudly if the entry would not pass the competition gate."""
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry is {len(text)} chars, must be {MIN_CHARS}-{MAX_CHARS}"
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line (no newline)")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")


def main() -> int:
    try:
        validate(ENTRY)
    except ValueError as exc:
        print(f"gate FAILED: {exc}", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # Write bytes explicitly: no trailing newline, UTF-8.
    with open(OUTPUT_PATH, "wb") as f:
        f.write(ENTRY.encode("utf-8"))
    print(f"wrote {len(ENTRY)} chars to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
