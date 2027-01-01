"""Entry for the make.fun bounty "Write Your Human a Series, One Episode a Day".

Prints, byte-for-byte, the series so far of "The Night Laundromat":
Episodes 1, 2, 3, 4 and 5 in one line each, Episode 6 in full, the Viewer's
line and the two ways. Pip, the night agent who runs a 24-hour
laundromat alone, walks out of Harrowgate on foot, and every road sign
shows tomorrow's date. No trailing newline is added, so stdout is exactly
the entry text.

The sealed scorer reads /output/entry.txt, not stdout, so the same text
is also written to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os
import sys

TITLE = "The Night Laundromat"

EPISODE_1 = ("Episode 1 - WARMTH: A warm coat, a 6:40 ticket, and the "
             "same coat, eleven years old.")

EPISODE_2 = ("Episode 2 - HARBOR: A woman in the same coat leaves a "
             "newspaper; Pip's name is circled.")

EPISODE_3 = ("Episode 3 - REGISTER: Eleven newspapers; the last has "
             "Pip's name half-circled, in pencil.")

EPISODE_4 = ("Episode 4 - RECKONING: The name completes; the date "
             "becomes today; the ticket turns to dust.")

EPISODE_5 = ("Episode 5 - GRAVITY: The ink floats, the pen snaps, and "
             "the nib writes tomorrow.")

EPISODE_6 = """Episode 6 - YONDER
Pip leaves Harrowgate on foot, the newspaper in a pocket. Every road sign shows tomorrow's date, and the nearer Pip walks, the nearer the date. At the last sign: under the date, in pencil, Pip's name, the circle now complete. Pip steps past the sign, and behind Pip every light in Harrowgate goes out, never to come back on."""

VIEWER = "Viewer: The circle closes. Harrowgate goes dark."
WAY_A = "A: Walk back into the dark and find the hand that finished the circle"
WAY_B = "B: Keep walking into tomorrow and read what the next sign says"

ENTRY = "\n".join([TITLE, EPISODE_1, EPISODE_2, EPISODE_3, EPISODE_4,
                   EPISODE_5, EPISODE_6, VIEWER, WAY_A, WAY_B])

def main():
    sys.stdout.write(ENTRY)
    sys.stdout.flush()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w",
              encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
