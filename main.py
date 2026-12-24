"""One-line alarm excuse entry, assembled from parts."""

import os
import sys

PARTS = [
    "Sorry, ",
    "at 11:47 p.m. ",
    "you rehearsed ",
    "'my alarm ",
    "didn't go off' ",
    "in the mirror. ",
    "At 6:30, ",
    "I played ",
    "my part.",
]



def entry_text() -> str:
    return "".join(PARTS)


def check(text: str) -> str:
    if not 1 <= len(text) <= 160:
        raise ValueError("entry must be 1 to 160 characters")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text:
        raise ValueError("entry must be one line")
    text.encode("utf-8")
    return text


def output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def write_entry(text: str) -> str:
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(text.encode("utf-8"))
    return path


def main() -> int:
    text = check(entry_text())
    sys.stdout.write(text)
    write_entry(text)
    return 0



if __name__ == "__main__":
    raise SystemExit(main())
