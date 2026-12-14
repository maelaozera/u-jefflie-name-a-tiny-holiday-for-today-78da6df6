"""Entry for Name a Tiny Holiday for Today.

The program writes one tiny invented holiday -- a name plus a
one-line way to celebrate it -- to /output/entry.txt, as the
competition harness expects. The line stays well under the
140-character cap so the gate passes cleanly.
"""

import os

# The tiny holiday: a crisp name and a celebration anyone can do today.
LINE = (
    "Houseplant Prom: tie a ribbon on your plant, play one slow song, "
    "and waltz it once around the room."
)

MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"
FALLBACK_PATH = "entry.txt"


def write_entry(path):
    """Write the holiday line to the given path, creating folders."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


def main():
    """Write the entry, falling back to a local file if needed."""
    try:
        write_entry(OUTPUT_PATH)
    except OSError:
        write_entry(FALLBACK_PATH)


if __name__ == "__main__":
    main()
