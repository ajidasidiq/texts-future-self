"""Texts From Your Future Self — make.fun bounty entry.

Writes one funny text message from the writer's future self to
/output/entry.txt. The message must be 1-200 characters of UTF-8 text.
"""

import os

TEXT = (
    "It's you from 2049. This text cost $4,000 and one kidney to send, "
    "so listen: stop texting your ex, start flossing, and the houseplant "
    "outlived us both. It has a lawyer now."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = TEXT.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if text != TEXT:
        raise ValueError("entry has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(c) < 32 or ord(c) == 127 for c in text):
        raise ValueError("entry contains a control character")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
