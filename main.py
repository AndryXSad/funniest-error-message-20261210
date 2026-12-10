"""Funniest Error Message for Real Life Wins.

Writes a single-sentence error message for an everyday human problem
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
Standard library only; no network, no input files.
"""

import os

TEXT = (
    "Error 0x0000009F: The meeting that could have been an email "
    "has now become a second meeting about the first one."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
