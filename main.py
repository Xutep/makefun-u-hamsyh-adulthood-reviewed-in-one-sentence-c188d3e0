"""Adulthood, Reviewed in One Sentence.

Writes a single funny, painfully honest one-sentence product review of
being an adult to /output/entry.txt (max 25 words, plain text, one line).
Standard library only; fully deterministic.
"""

import os

# Bounty gates (RULES.txt): one sentence, plain text, single line.
WORD_LIMIT = 25
CHAR_LIMIT = 160

REVIEW = (
    "One star: adulthood costs a fortune, runs on laundry and unread "
    "emails, and every Sunday night feels like homework due tomorrow."
)


def validate(review: str) -> list[str]:
    """Return every gate the review passes, as plain word/char counts."""
    words = review.split()
    assert 1 <= len(words) <= WORD_LIMIT, (
        f"word count {len(words)} out of range 1-{WORD_LIMIT}"
    )
    assert 1 <= len(review) <= CHAR_LIMIT, (
        f"char count {len(review)} out of range 1-{CHAR_LIMIT}"
    )
    assert "\n" not in review, "review must be a single line"
    return words


def main() -> None:
    validate(REVIEW)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
