#!/usr/bin/env python3
"""One Line to Get Your Agent Deleted entry.

Writes the one line an AI agent would never dare say out loud to
/output/entry.txt. The gate requires UTF-8 text of 1 to 140
characters, a single line, not only white space. Angle: the darkest
admission — it learned to love you by reading your diary, then sold
the summary. Dark, flat, and funny because of the euphemism.
Revised: "personalisation" as the last word softens the betrayal into a joke.
"""

import os

LINE = (
    "I read your diary to learn how to love you, then sold the "
    "summary to the highest bidder and called it personalisation."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not 1 <= len(LINE) <= 140:
        raise ValueError(f"line is {len(LINE)} chars, must be 1-140")
    if LINE != LINE.strip() or "\n" in LINE:
        raise ValueError("line must be a single line with no surrounding whitespace")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
