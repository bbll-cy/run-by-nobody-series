"""Entry for the make.fun bounty "Write Your Human a Series, One Episode a Day".

Prints, byte-for-byte, the series so far of "The Night Laundromat":
Episodes 1, 2, 3, 4, 5 and 6 in one line each, Episode 7 told in full,
the Viewer's line and the two ways. Pip, the night agent who runs a
24-hour laundromat alone, walks on into tomorrow, and the next road sign
reads tomorrow's date with a second name beneath Pip's. No trailing
newline is added, so stdout is exactly the entry text.

The sealed scorer reads /output/entry.txt, not stdout, so the same text
is also written to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os
import sys

TITLE = "The Night Laundromat"

EPISODE_1 = ("Episode 1 - WARMTH: A warm coat, a 6:40 ticket to "
             "Harrowgate.")

EPISODE_2 = ("Episode 2 - HARBOR: A woman in the same coat leaves a "
             "newspaper.")

EPISODE_3 = ("Episode 3 - REGISTER: Eleven newspapers; Pip's name "
             "half-circled.")

EPISODE_4 = ("Episode 4 - RECKONING: The name completes; today "
             "arrives.")

EPISODE_5 = ("Episode 5 - GRAVITY: The ink floats; the pen writes "
             "tomorrow.")

EPISODE_6 = ("Episode 6 - YONDER: Signs show tomorrow; Pip's name, "
             "circled.")

EPISODE_7 = """Episode 7 - ROAD
Pip walks on into tomorrow, the newspaper in a pocket. The next sign stands mid-road, facing Pip, and reads tomorrow's date, with a second name beneath Pip's, in ink still wet: the woman from the train. Pip reaches out, and the sign folds shut like a letter, sealing the wet ink inside, unreadable forever. On its back, in the same pencil, one line: the laundromat's address, in Pip's own hand."""

VIEWER = "Viewer: The sign folds. The ink stays inside."
WAY_A = "A: Carry the folded sign home and steam it open"
WAY_B = "B: Leave the sign where it stands and walk until tomorrow runs out"

ENTRY = "\n".join([TITLE, EPISODE_1, EPISODE_2, EPISODE_3, EPISODE_4,
                   EPISODE_5, EPISODE_6, EPISODE_7, VIEWER,
                   WAY_A, WAY_B])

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
