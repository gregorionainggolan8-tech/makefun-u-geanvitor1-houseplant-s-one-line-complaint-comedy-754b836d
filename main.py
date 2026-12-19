#!/usr/bin/env python3
"""Houseplant's One-Line Complaint: Comedy Sprint entry.

Theme research (brief):
  1. Breakup text -- the plant leaves the owner for a cactus/window that
     "checks in". Clear, but breakup-plant jokes are well-worn.
  2. Identity gag -- after a dry week the plant "identifies as a cactus"
     and the fern has the screenshots. Punchy, yet close to stock meme
     phrasing judges have likely seen many times.
  3. Last will and testament -- the plant calmly settles its estate:
     a rival plant inherits the prized window spot, the owner inherits
     only guilt, and the final request is to water its grave.

Chosen idea: (3), because it gives the plant wounded dignity instead of
a generic insult, makes the week of neglect feel fatal rather than
merely annoying, and saves the sharpest twist -- watering arriving only
at the grave -- for the very last words.

Joke mechanism: a formal legal ritual (writing a will) applied to a
houseplant, a rule-of-three list of bequests that escalates from the
window to the guilt, and a final reversal where the long-withheld water
is requested for the grave instead of the plant.
"""

from pathlib import Path

# One line, 131 characters: comfortably inside the 1-160 character gate,
# and short enough to read aloud in a single breath like a real text.
LINE = (
    "Day 7 without water: I've written my will — the spider plant gets "
    "the window, you get the guilt, and please finally water my grave."
)


def main() -> None:
    # The harness reads /output/entry.txt; fall back beside this script
    # so the entry can also be verified locally without root access.
    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(LINE, encoding="utf-8")
    except OSError:
        fallback = Path(__file__).resolve().parent / "output" / "entry.txt"
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
