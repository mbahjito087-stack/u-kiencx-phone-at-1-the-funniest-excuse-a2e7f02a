#!/usr/bin/env python3
"""Phone at 1%: The Funniest Excuse.

The joke: a phone at 1% battery does not go quietly — it begs, and it
bargains. The one bargaining chip only a phone holds is everything it has
seen: the 3 a.m. searches its owner would rather nobody knew about. So the
dying phone offers to take those searches to its grave in exchange for the
charger — an idiom for keeping a secret that is also literally true, since
the grave is seconds away. Then it starts to name the worst search of all
and dies mid-sentence before it can finish the threat. The punchline is the
cut itself: the battery gives out exactly where the secret was about to land.

Writes the single line (at most 140 characters) to /output/entry.txt, falling
back to output/entry.txt when /output is not available.
"""

import os

LINE = (
    "Please, plug me in and I'll take every 3 a.m. search you've ever made "
    "to my grave. Even the one about—"
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(f"Wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
