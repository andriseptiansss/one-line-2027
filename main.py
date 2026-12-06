#!/usr/bin/env python3
"""One Line, 2027 - make.fun entry.

Writes a single bold sentence (at most 200 characters) predicting
Bitcoin, gold and AI in 2027 to /output/entry.txt, and prints it.
"""

from pathlib import Path

ENTRY = (
    "In 2027, Bitcoin hits $250,000 as AI agents buy the dip for their "
    "owners \u2014 and gold becomes the asset your grandfather brags about "
    "at dinner."
)


def validate_text(text: str) -> str:
    """One Line, 2027 gate: 1-200 characters, not only white space."""
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be a single sentence")
    return text


def main() -> None:
    text = validate_text(ENTRY)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    if out.read_text(encoding="utf-8") != text:
        raise RuntimeError("read-back of /output/entry.txt differs")
    print(text)


if __name__ == "__main__":
    main()
