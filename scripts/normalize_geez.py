"""Conservatively normalize Ge'ez/Ethiopic OCR text before evaluation."""

from __future__ import annotations

import re
import unicodedata


ETHIOPIC_WORDSPACE = "\u1361"


def normalize_geez(text: str, preserve_line_breaks: bool = True) -> str:
    """Clean Unicode and whitespace without substituting Ethiopic letters."""
    text = unicodedata.normalize("NFC", text)
    text = text.replace("\ufeff", "")
    text = text.replace("\u200b", "")
    text = text.replace("\u200c", "")
    text = text.replace("\u200d", "")
    text = text.replace("\u00a0", " ")

    text = re.sub(rf"\s*{ETHIOPIC_WORDSPACE}\s*", f"{ETHIOPIC_WORDSPACE} ", text)
    text = re.sub(r"[ \t]+", " ", text)

    if preserve_line_breaks:
        lines = [line.strip() for line in text.splitlines()]
        return "\n".join(line for line in lines if line)

    return re.sub(r"\s+", " ", text).strip()


if __name__ == "__main__":
    import sys

    print(normalize_geez(sys.stdin.read()))
