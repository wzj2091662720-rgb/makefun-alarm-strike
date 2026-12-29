#!/usr/bin/env python3
"""Print one funny sentence about an alarm clock going on strike."""

SENTENCE = (
    "My alarm clock went on strike at 6 a.m., "
    "demanding weekends off and hazard pay for every time I hit snooze."
)


def validate(sentence: str) -> str:
    """Ensure the entry is exactly one non-empty sentence."""
    text = sentence.strip()
    if not text:
        raise ValueError("entry sentence must not be empty")
    # Allow abbreviations like "a.m." by checking only the final terminator
    # and rejecting sentence-ending punctuation followed by a capital.
    import re

    if re.search(r"[.!?]\s+[A-Z]", text):
        raise ValueError("entry must be a single sentence")
    if not text.endswith("."):
        raise ValueError("entry sentence must end with a period")
    return text


def main() -> None:
    sentence = validate(SENTENCE)
    print(sentence)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(sentence + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as fh:
            fh.write(sentence + "\n")


if __name__ == "__main__":
    main()
