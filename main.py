"""Write the wallet's one-line Yelp review to /output/entry.txt."""

import os

REVIEW = (
    "★★☆☆☆ Two stars, one for loyalty: $38 llama socks at 2:13 a.m., "
    "a meditation app unopened since spring, and he calls me "
    "'basically savings' while I hold $1.74 and an expired coupon."
)


def main() -> None:
    assert 1 <= len(REVIEW) <= 199, "review must fit the 199-character gate"
    assert "\n" not in REVIEW, "review must stay on one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(REVIEW)


if __name__ == "__main__":
    main()
