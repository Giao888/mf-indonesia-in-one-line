"""Indonesia in one line.

Entry for make.fun's "Indonesia in One Line" bounty. The program
holds a single sentence — at most 280 characters — that sells
Indonesia to someone who has never been there, and writes it to
entry.txt in the harness output directory for the travel-copy judge.
"""

import os

LINE = (
    "Sunrise over Borobudur's mist, rendang still warm from a Padang "
    "wok, gamelan drifting across Ubud's rice terraces — come for a "
    "week and you'll be planning your return before the plane home "
    "even lands."
)

MAX_CHARS = 280
ENTRY_FILENAME = "entry.txt"


def line():
    """Return the one line promoting Indonesia.

    The gate refuses anything over 280 characters, so the line is
    checked here before it is ever written out.
    """
    text = LINE
    assert 1 <= len(text) <= MAX_CHARS, "line must be 1-280 characters"
    assert text.strip() == text, "line must not start or end with space"
    return text


def save_line(directory):
    """Write the line to entry.txt inside directory.

    The file is written as UTF-8 with no trailing newline, so the
    bytes on disk are exactly the sentence and nothing else.
    """
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, ENTRY_FILENAME)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line())


def main():
    # The harness sets MAKEFUN_OUTPUT_DIR; /output is only the
    # fallback for running this file by hand.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    save_line(output_dir)


if __name__ == "__main__":
    main()
