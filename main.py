"""The Soft One Remembers — a memory-foam pillow files its complaint.

The whole joke is built on taking the product name literally. Memory foam
is sold as a material that remembers the shape of your head; this pillow
has decided it also remembers everything else, and it has kept receipts.
That single turn lets the grievance stay specific to a pillow instead of
drifting into a generic grumble about a messy owner: nobody else is
pressed against your face at 2 a.m., close enough to catalogue the crying,
the crumbs from a snack eaten in bed, and the sneezes aimed straight into
the fabric.

The middle of the line is a small escalating archive — cry, crumb, sneeze —
moving from the tender to the gross in three beats, which is exactly the
range of a pillow's working life. Then the punchline flips the insult:
after enduring all of that without ever pushing back, the pillow is still
the one labelled "the soft one", as if softness were weakness rather than
the only reason the owner slept at all. Landing the funniest phrase last
keeps the sentence tight, and the full line sits comfortably inside the
160-character gate with nothing wasted on setup.

This program does the smallest honest job: it writes that one sentence,
exactly as drafted, to entry.txt inside whatever output directory the
grader provides, and prints nothing extra into the file.
"""

import os
from pathlib import Path

# The entry itself: one sentence, spoken by the pillow, ending on the
# reversal that makes the complaint sting. Kept as a single literal so the
# text that reaches the judge is byte-for-byte the text that was drafted,
# with no joining, trimming, or decoration in between.
ENTRY_TEXT = (
    "I'm memory foam — I remember every 2 a.m. cry, crumb, and sneeze, "
    "and you still call me the soft one."
)


def main() -> None:
    # Revision pass: guard the gate before writing. The sealed scorer only
    # accepts 1–160 characters, so fail loudly here rather than silently
    # shipping an invalid file if the line is ever edited past the cap.
    # The drafted sentence is 101 characters, well inside the limit, which
    # is part of why the punchline can afford its three-beat archive.
    if not 1 <= len(ENTRY_TEXT) <= 160:
        raise ValueError(f"entry is {len(ENTRY_TEXT)} chars, gate is 1-160")
    # The grader hands us an output directory through the environment;
    # fall back to the conventional /output mount when it does not, so the
    # same file works locally and under the sandbox without edits.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # Write the sentence and nothing else — no trailing newline, no title,
    # no explanation — because the judge reads the file exactly as given.
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
