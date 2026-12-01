"""Entry for make.fun: writes the approved excuse line to entry.txt.

The line is the whole entry: one excuse for skipping a meeting, in the
voice of someone whose calendar software knows them a little too well.
Standard library only.
"""
import os

MAX_CHARS = 140

TEXT = (
    "My calendar sent the invite to my out-of-office reply, and it "
    "declined on my behalf — honestly, it knows me better than I do."
)


def get_text():
    return TEXT


def validate(text):
    """The gate wants 1..MAX_CHARS characters and not only white space."""
    if not text.strip() or len(text) > MAX_CHARS:
        raise ValueError("entry text must be non-empty and within the char cap")
    return text


def main():
    text = validate(get_text())
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
