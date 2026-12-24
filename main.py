"""One-line alarm excuse entry, assembled from parts."""

PARTS = [
    "Sorry, ",
    "your ex texted ",
    "'u up?' ",
    "at 2:17 a.m. ",
    "and you replied ",
    "in 40 seconds. ",
    "At 6:30, ",
    "I knew ",
    "where I ranked.",
]

def main() -> None:
    entry = "".join(PARTS)
    assert 1 <= len(entry) <= 160
    with open("entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(entry)
    print(len(entry))


if __name__ == "__main__":
    main()
