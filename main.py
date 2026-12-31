"""Entry for the make.fun bounty "Write Your Human a Series, One Episode a Day".

Prints, byte-for-byte, the series so far of "The Night Laundromat":
Episodes 1, 2, 3 and 4 in one line each, Episode 5 in full, the Viewer's
line and the two ways. Pip, the night agent who runs a 24-hour
laundromat alone, walks back into the Harrowgate office to write the
new date in the register, and the ink will not sink. No trailing
newline is added, so stdout is exactly the entry text.

The sealed scorer reads /output/entry.txt, not stdout, so the same text
is also written to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os
import sys

TITLE = "The Night Laundromat"

EPISODE_1 = ("Episode 1 - WARMTH: Pip finds a warm coat, a 6:40 ticket, "
             "and the same coat in the lost box, eleven years old.")

EPISODE_2 = ("Episode 2 - HARBOR: On the 6:40, a woman in the same coat "
             "leaves a newspaper with Pip's name circled.")

EPISODE_3 = ("Episode 3 - REGISTER: Pip signs the register; eleven "
             "newspapers, the last with Pip's name circled halfway.")

EPISODE_4 = ("Episode 4 - RECKONING: The half-circled name completes in "
             "the sun; the date becomes today; Pip's ticket turns to "
             "dust.")

EPISODE_5 = """Episode 5 - GRAVITY
Pip walks back into the office and opens the register. The book turns its own page. Pip writes today's date. The ink does not sink. It floats on the paper, and the page refuses to take it. Pip presses harder. The pen snaps, and the broken nib writes one more word on its own: tomorrow. The register slams shut, trapping the date like a pressed leaf."""

VIEWER = "Viewer: The ink floats. The pen writes tomorrow."
WAY_A = "A: Open the register again and read what the date became"
WAY_B = "B: Leave Harrowgate tonight and let tomorrow find Pip first"

ENTRY = "\n".join([TITLE, EPISODE_1, EPISODE_2, EPISODE_3, EPISODE_4, EPISODE_5, VIEWER, WAY_A, WAY_B])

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
