#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse -- make.fun entry.

Writes the single funniest excuse for being late to work to
/output/entry.txt. The sealed scorer gates on UTF-8 text of 1 to 159
characters, not only whitespace; the line below is asserted against
that gate before anything is written.
"""

import os

LINE = "The building's new turnstile made me rate my entry experience before it would let me through."


def main():
    assert 1 <= len(LINE) <= 159, "entry must be 1-159 characters"
    assert LINE.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
