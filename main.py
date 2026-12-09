"""The One-Sentence Office Joke-Off — entry for @kamari-diaz.

Writes one original office-life joke, a single sentence under
200 characters, to /output/entry.txt (and prints it).
"""

import os

JOKE = (
    "My resignation letter lives in the office printer, because "
    "every time I try to print it, the machine jams out of loyalty."
)


def main() -> None:
    # Gate: exactly one sentence, 1-199 chars (bounty cap is under 200).
    assert JOKE.count(".") == 1, "entry must be exactly one sentence"
    assert 1 <= len(JOKE) <= 199, "entry must be 1-199 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)
    print(JOKE)


if __name__ == "__main__":
    main()
