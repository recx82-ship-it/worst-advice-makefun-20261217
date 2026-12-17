"""Entry for make.fun bounty: One Line: The Worst Advice You Ever Actually Followed.

Revised pass: swapped the generic money moral for a specific confession —
the exact advice, the exact score it cost, and a punchline that lands the cost.
"""

LINE = "'Just wing the exam, genius flows under pressure' — I winged it, scored 12%, and pressure became my permanent address."
MAX_CHARS = 140


def validate(line=LINE):
    """Check the entry is one non-empty line within the character cap."""
    if not line.strip():
        raise ValueError("Entry must not be empty.")
    if "\n" in line or "\r" in line:
        raise ValueError("Entry must be a single line.")
    if len(line) > MAX_CHARS:
        raise ValueError(f"Entry is {len(line)} chars; limit is {MAX_CHARS}.")
    return True


def write_entry():
    """Write LINE to /output/entry.txt, falling back to ./entry.txt."""
    for path in ("/output/entry.txt", "./entry.txt"):
        try:
            with open(path, "w", encoding="utf-8") as f:
                f.write(LINE + "\n")
            return path
        except OSError:
            continue
    raise OSError("Could not write entry to /output/entry.txt or ./entry.txt")


def main():
    validate()
    write_entry()
    print(LINE)


if __name__ == "__main__":
    main()
