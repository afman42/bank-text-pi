#!/usr/bin/env python3
"""Write the 2 A.M. bank-account one-liner to entry.txt."""
import os

ENTRY_TEXT = "2:03 A.M. and it's your checking account: $89 just left for a glow-in-the-dark bidet, so I've hidden the rent and I'm telling no one, not even you tomorrow."


def validate(text):
    if "\n" in text or not 1 <= len(text) < 180:
        raise ValueError("entry must be a single line under 180 characters")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if not text.startswith("2:03 A.M."):
        raise ValueError("entry must start with '2:03 A.M.'")
    for token in ("$89", "bidet", "rent"):
        if token not in text:
            raise ValueError(f"entry must mention {token!r}")


def main():
    validate(ENTRY_TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
