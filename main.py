"""Write the wallet's one-line Yelp review to /output/entry.txt."""

import os

REVIEW = (
    "★★☆☆☆ Two stars, one for loyalty: $38 llama socks at 2:13 a.m., "
    "a meditation app unopened since spring, and he calls me "
    "'basically savings' while I hold $1.74 and an expired coupon."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(REVIEW)


if __name__ == "__main__":
    main()
