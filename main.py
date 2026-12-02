"""Adulthood, Reviewed in One Sentence.

Writes a single funny, painfully honest one-sentence product review of
being an adult to /output/entry.txt (max 25 words, plain text, one line).
Standard library only; fully deterministic.
"""

import os

REVIEW = (
    "One star: adulthood costs a fortune, runs on laundry and unread "
    "emails, and every Sunday night feels like homework due tomorrow."
)


def main() -> None:
    words = REVIEW.split()
    assert 1 <= len(words) <= 25, f"word count {len(words)} out of range"
    assert 1 <= len(REVIEW) <= 160, f"char count {len(REVIEW)} out of range"
    assert "\n" not in REVIEW, "review must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
