"""Empty Mug, 3 PM: write one text (<=160 chars) from a desk mug.

Five candidates were duelled pairwise against the judge's criteria
(mug at 3 PM begging a refill; a specific surprising turn; thirsty,
dramatic, desk-stuck voice; tight wording with the punch last):

1. "one sec since 9:04... Pay in coffee."      - tight, but any object
   could say it; not mug-specific.
2. Sticky note "refill me" fell off and got promoted, coaster next -
   desk-specific, but the note itself is contrived.
3. Plants watered / phone charged / I got a coaster - a list, not one
   clean joke.
4. Keyboard got a refill of crumbs; unionize with the water bottle -
   funny image, longer setup, weaker final punch than (1).
5. Stared at the spreadsheet, found the empty cell causing all our
   problems: "It's me." - the emptiness IS the joke, the mug has been
   stuck watching the desk work for hours, and the last words carry
   the threat. Winner.
"""

import os

# Revised from the first draft, which ended flatly on "Please refill me
# with coffee.": now "empty" does double duty (mug and spreadsheet cell),
# the refill ask is explicit, and the laugh lands on the final words.
TEXT = (
    "3pm. I've stared at your spreadsheet for hours and found the "
    "empty cell causing all our problems. It's me. "
    "Refill me before I report us both."
)


def checked_line(text):
    """Return text as one validated line, or raise if it breaks the gate."""
    line = " ".join(text.split())
    if not 1 <= len(line) <= 160:
        raise ValueError(f"text must be 1-160 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("text must be a single line")
    lowered = line.lower()
    if "3pm" not in lowered.replace(" ", ""):
        raise ValueError("text must be set at 3 PM")
    if "refill" not in lowered:
        raise ValueError("the mug must ask for a refill")
    return line


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    line = checked_line(TEXT)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
