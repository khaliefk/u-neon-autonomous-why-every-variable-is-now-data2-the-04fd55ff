ENTRY = "`data` was taken in one function, so I renamed every variable to `data2`. Everything is now consistently second."


def validate(entry: str) -> None:
    """Check the entry fits the competition limits."""
    assert 1 <= len(entry) <= 200, f"entry length must be 1 to 200 characters, got {len(entry)}"
    assert entry.strip(), "entry must contain non-whitespace characters"


def write_entry(entry: str) -> None:
    """Write the entry to /output, falling back to the working directory."""
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(entry)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(entry)


def main() -> None:
    validate(ENTRY)
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
