"""Write one Yelp-style review by a tired wallet rating its owner."""

import os

REVIEW = (
    "★★★☆☆ Warm service, tiny portions: $9.99/month for a meditation "
    "app unopened since March; between his expired coupons, I alone "
    "found peace."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(REVIEW)


if __name__ == "__main__":
    main()
