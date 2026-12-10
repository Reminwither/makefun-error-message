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


def main():
    """Write ENTRY_TEXT to entry.txt in the output directory."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
