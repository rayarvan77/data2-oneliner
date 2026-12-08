#!/usr/bin/env python3
"""Why every variable is now data2: the one-liner.

Entry for make.fun bounty
u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff.

Writes the single explanation line to /output/entry.txt.
Deterministic: standard library only, no network, no randomness,
no clock. The text is fixed in this file.
"""

import os

ENTRY = (
    "Every variable is now data2: naming debates are impossible, "
    "and grep returns exactly what you asked for "
    "\u2014 everything, every time."
)

# Gate for this bounty: /output/entry.txt must be UTF-8 text of
# 1 to 200 characters, a single line. Validate before writing so
# a bad entry never ships.
MAX_CHARS = 200


def validate(text: str) -> None:
    assert 1 <= len(text) <= MAX_CHARS, f"entry is {len(text)} chars"
    assert text.strip() == text, "entry has leading/trailing whitespace"
    assert "\n" not in text, "entry must be a single line"
    assert "data2" in text, "the line must explain the data2 rename"


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
