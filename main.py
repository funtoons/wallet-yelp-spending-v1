"""Write the wallet's one-line Yelp review to /output/entry.txt."""

import os

ENTRY = (
    "★☆☆☆☆: He paid $14.99/month for a meditation app he hasn't opened "
    "since March, then panic-bought an $89 'calm' candle at 2 a.m. "
    "I am not his wallet; I'm his accomplice with a zipper."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
