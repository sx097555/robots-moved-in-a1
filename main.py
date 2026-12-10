#!/usr/bin/env python3
"""The Robots Moved In: One-Line Joke Contest.

Writes one single-line joke about robots quietly taking over everyday
life to /output/entry.txt. The gate requires UTF-8 text of 1-240
characters, not only whitespace, so the program asserts the length
before writing.

The joke: the toaster stops being a passive appliance and becomes a
food critic — it grades breakfast, leaves a one-star review, and
tells its owner to try harder tomorrow. The takeover lands in the
most ordinary routine there is: making toast.
"""

import os

JOKE = (
    "My toaster now grades my breakfasts \u2014 yesterday it left my wholemeal "
    "a one-star review and told me to try harder tomorrow."
)

MIN_CHARS = 1
MAX_CHARS = 240


def main() -> None:
    joke = JOKE.strip()
    assert "\n" not in joke, "entry must be a single line"
    assert MIN_CHARS <= len(joke) <= MAX_CHARS, (
        f"entry is {len(joke)} characters, must be {MIN_CHARS}-{MAX_CHARS}"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(joke)
    print(joke)
    print(f"({len(joke)} characters)")


if __name__ == "__main__":
    main()
