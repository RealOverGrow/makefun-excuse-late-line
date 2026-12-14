#!/usr/bin/env python3
"""One-line excuse for being late.

Writes exactly one line to $OUTPUT_DIR/entry.txt (default /output).
Nothing else is written anywhere; never a repo-local output path.
"""
import os

ENTRY = (
    "Sorry I'm late: Mrs. Delgado's 4-pound chihuahua swallowed my house "
    "key at 8:03, the vet X-rayed it like a $14 engagement ring, and I "
    "had to wait for nature to return my property."
)


def main() -> None:
    # Gate: one line, UTF-8, 1-300 characters, not only white space.
    assert 1 <= len(ENTRY) <= 300, f"entry is {len(ENTRY)} chars, gate is 1-300"
    assert ENTRY.strip() and "\n" not in ENTRY
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
