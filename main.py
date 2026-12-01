#!/usr/bin/env python3
"""Write the housecat's one-line apology to /output/entry.txt.

Pure stdlib, deterministic: the same single sentence every run.
The output directory defaults to /output (the grader's mount point);
set MAKEFUN_OUT_DIR to redirect it for a local test run.
"""

import os

ENTRY = (
    "I sincerely apologise for baptising your keyboard in coffee, "
    "but you put the cup in my sunspot, and warm keys are mine by right."
)

OUT_DIR = os.environ.get("MAKEFUN_OUT_DIR", "/output")
OUT_PATH = os.path.join(OUT_DIR, "entry.txt")


MAX_ENTRY_CHARS = 200


def check_entry(text: str) -> None:
    """Enforce the competition gate before writing anything.

    The sealed scorer accepts UTF-8 text of 1 to 200 characters, not
    only white space; the entry must also be one single sentence.
    """
    if not 1 <= len(text) <= MAX_ENTRY_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate allows 1-200")
    if not text.strip():
        raise ValueError("entry is only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry has leading or trailing white space")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    text.encode("utf-8")  # raises if the text is not valid UTF-8


def main() -> None:
    check_entry(ENTRY)
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
