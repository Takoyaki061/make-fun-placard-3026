#!/usr/bin/env python3
"""Placard from 3026: Explain a 2026 Household Object to Future Archaeologists.

Writes one sentence of museum wall copy to /output/entry.txt: a year-3026
gallery label treating an ordinary 2026 household object as an artifact.
The chosen placard was critique-picked from 12 candidates (DeepSeek brutal
brainstorming) against the kit's judge criteria: deadpan single-sentence
museum voice, wit that lands on its own, specificity about the real object
and its habits, and economy.
"""

import os

PLACARD = (
    "Air fryer, domestic, 2020s: users pulled the basket free mid-cycle "
    "and shook it against the counter to redistribute the contents, "
    "a gesture performed nightly and seldom measured."
)


def _validate(text: str) -> str:
    """Gate the placard the way the server's scorer will: UTF-8 text of
    1-280 characters, not only whitespace, and a single sentence."""
    text = text.strip()
    assert text and not text.isspace(), "placard must not be blank"
    assert 1 <= len(text) <= 280, f"placard is {len(text)} chars, must be 1-280"
    # One sentence: exactly one sentence-ending period, at the end.
    assert text.count(".") == 1 and text.endswith("."), (
        "placard must be exactly one sentence"
    )
    return text


def main() -> None:
    text = _validate(PLACARD)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
