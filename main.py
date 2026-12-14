#!/usr/bin/env python3
"""Entry for make.fun bounty
u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1
("What Your Phone Battery Really Thinks of You Wins").

The brief asks for one sentence, 25 words or fewer, spoken by a phone
battery sitting at 3% and passing judgement on its owner's choices.
The chosen line leans on a single oddly specific detail -- a 40-minute
rug-restoration video -- to prove the battery watched the whole day,
then flips the blame with the final word: the battery was drained by
the owner and then called unreliable for it. 14 words, 86 characters,
well inside the sealed gate (1-200 characters).

Running this writes the line to /output/entry.txt with no trailing
newline (the gate counts characters) and echoes it to stdout.
Python 3 standard library only; no network, no dependencies.
"""
from pathlib import Path

LINE = (
    "3% left. You spent me on a 40-minute rug-restoration video, "
    "then called me unreliable."
)

OUTPUT = Path("/output/entry.txt")


def check_gate(text: str) -> None:
    """Fail loudly if the line ever drifts outside the sealed gate."""
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert len(text.split()) <= 25, "brief caps the sentence at 25 words"
    assert text.strip() == text and "\n" not in text, "one clean line only"


def emit() -> None:
    check_gate(LINE)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    emit()
