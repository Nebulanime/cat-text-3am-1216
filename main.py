"""Write the bounty entry to /output/entry.txt.

The entry must stay on one line, fit within 120 characters, and be written
exactly as specified -- no trailing newline.
"""

import os

MAX_CHARS = 120
OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")

ENTRY_TEXT = (
    "Your alarm's in four hours. Thought you'd want to start dreading it "
    "now, together."
)


def validate_entry(text):
    """Reject blank, multi-line, or over-limit entry text."""
    if not text or not text.strip():
        raise ValueError("entry text must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry text must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry text is {} chars, over the {} char limit".format(
                len(text), MAX_CHARS
            )
        )


def write_entry(path):
    """Write the validated text verbatim, without a trailing newline."""
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY_TEXT)


def main():
    validate_entry(ENTRY_TEXT)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    write_entry(OUTPUT_FILE)


if __name__ == "__main__":
    main()
