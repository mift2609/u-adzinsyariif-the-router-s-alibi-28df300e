#!/usr/bin/env python3
"""The Router's Alibi — make.fun micro-bounty entry.

A single funny line, written from a WiFi router's point of view.
Standard library only, no network access.
"""

import os

ENTRY_TEXT = (
    "I didn't drop the connection \u2014 I was framed by the microwave. "
    "It was flashing 00:00 again, so I took a break."
)


def main() -> None:
    text = ENTRY_TEXT.strip()

    # The entry must be a single line of 1-140 characters.
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)

    print(text)


if __name__ == "__main__":
    main()
