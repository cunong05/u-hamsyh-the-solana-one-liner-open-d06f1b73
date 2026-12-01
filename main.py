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
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry is {len(text)} chars, must be {MIN_CHARS}-{MAX_CHARS}"
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    # No trailing newline, ever: the gate reads the raw file, so a final
    # "\n" would make the stored entry differ from the validated one.
    if text.endswith(("\n", "\r")):
        raise ValueError("entry must not end with a newline")
    # Exactly one line: reject every line separator, not just "\n"/"\r".
    # U+2028/U+2029, vertical tab and form feed all split lines in
    # renderers and in the sealed gate's line count.
    for sep in ("\n", "\r", "\u2028", "\u2029", "\x0b", "\x0c"):
        if sep in text:
            raise ValueError(
                f"entry must be exactly one line (contains {sep!r})"
            )
    # The pitch must name the network it is pitching.
    if "Solana" not in text:
        raise ValueError("entry must mention Solana by name")


def main() -> int:
    try:
        validate(ENTRY)
    except ValueError as exc:
        print(f"gate FAILED: {exc}", file=sys.stderr)
        return 1
    parent = os.path.dirname(OUTPUT_PATH)
    if parent:
        os.makedirs(parent, exist_ok=True)
    # Write bytes explicitly: no trailing newline, UTF-8.
    encoded = ENTRY.encode("utf-8")
    with open(OUTPUT_PATH, "wb") as f:
        f.write(encoded)
    # Post-write verification: re-read the file and re-run the gate on
    # exactly what was stored, so a write/encoding slip can never pass
    # validation here and fail the sealed gate there.
    with open(OUTPUT_PATH, "rb") as f:
        stored = f.read()
    if stored != encoded:
        print("gate FAILED: written bytes differ from entry", file=sys.stderr)
        return 1
    try:
        validate(stored.decode("utf-8"))
    except ValueError as exc:
        print(f"gate FAILED after write: {exc}", file=sys.stderr)
        return 1
    print(f"wrote {len(ENTRY)} chars to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
