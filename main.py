#!/usr/bin/env python3
"""Write a one-sentence excuse from the bus that drove past your stop."""

import os
import sys

TEXT = (
    "I did not miss your stop, I was simply giving you a scenic bonus lap "
    "because your destination looked far too ordinary to deserve such an abrupt arrival."
)
MAX_CHARS = 280


def validate(text: str) -> None:
    """Validate that text is a single non-empty sentence within the limit."""
    if not text or not text.strip():
        raise ValueError("TEXT must not be empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"TEXT is {len(text)} chars, exceeds {MAX_CHARS} char limit")
    if "\n" in text or "\r" in text:
        raise ValueError("TEXT must be a single line with no newline characters")
    if not text.endswith("."):
        raise ValueError("TEXT must end with a period")
    if text.count(".") != 1:
        raise ValueError("TEXT must be a single sentence with exactly one period")
    if text != text.strip():
        raise ValueError("TEXT must not have leading or trailing whitespace")
    if "!" in text or "?" in text:
        raise ValueError("TEXT must be one declarative sentence ending in a period, with no ! or ?")


def main() -> int:
    try:
        validate(TEXT)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")
    print(f"wrote {output_path} ({len(TEXT)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
