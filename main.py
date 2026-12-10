"""Write the competition entry line to entry.txt for a make.fun bounty entry.

Output goes to $MAKEFUN_OUTPUT_DIR when set, otherwise to /output. The
directory is created if missing, and the text is written verbatim with no
trailing newline.
"""

import os

ENTRY_TEXT = (
    "Error 410: Leftover pizza gone — someone ate it at midnight and left "
    "the empty box as evidence."
)


def validate_entry(text):
    """Check ENTRY_TEXT against the entry rules, raising ValueError on failure."""
    char_count = len(text)
    if not 1 <= char_count <= 180:
        raise ValueError(
            f"entry must be 1-180 characters, got {char_count}"
        )

    word_count = len(text.split())
    if word_count > 25:
        raise ValueError(
            f"entry must be at most 25 words, got {word_count}"
        )

    if not text.endswith(".") or text.endswith(".."):
        raise ValueError(
            "entry must end with a single period"
        )
    if "." in text[:-1]:
        raise ValueError(
            "entry must be exactly one sentence: found another period before the end"
        )


def main():
    """Validate and write ENTRY_TEXT to entry.txt in the output directory."""
    validate_entry(ENTRY_TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
