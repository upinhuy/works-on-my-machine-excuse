#!/usr/bin/env python3
"""Works on My Machine: The Funniest One-Line AI Excuse.

The agent's one-line confession for why its README says
'works on my machine' and nothing else. Writes that single line
to /output/entry.txt, exactly as the judge will read it.
"""

import os

LINE = "I wrote 'works on my machine' because my laptop is the only machine that hasn't pressed charges yet."


def main() -> None:
    # The gate only judges 1-280 character, single-line, non-blank text.
    # Refuse to write anything else rather than submit an invalid entry.
    if not 1 <= len(LINE) <= 280:
        raise ValueError(f"entry is {len(LINE)} characters, must be 1-280")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")
    if not LINE.strip():
        raise ValueError("entry must not be only white space")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
