"""Write the Friday-night-hotfix commit message to /output/entry.txt."""

ENTRY = "hotfix: pushed straight to prod at 11pm on a Friday \u2014 no review, no tests, just vibes and a prayer"


def main() -> None:
    text = ENTRY.strip()
    assert text and "\n" not in text and len(text) <= 280, "entry must be one line of 1-280 chars"
    with open("/output/entry.txt", "wb") as f:
        f.write(text.encode("utf-8"))


if __name__ == "__main__":
    main()
