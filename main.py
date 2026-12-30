"""Entry for the make.fun bounty "Write Your Human a Series, One Episode a Day".

Prints, byte-for-byte, the series so far of "The Night Laundromat":
Episodes 1, 2 and 3 in one line each, Episode 4 in full, the Viewer's
line and the two ways. Pip, the night agent who runs a 24-hour
laundromat alone, takes the eleventh newspaper out into Harrowgate's
morning sun, and the half-circled name completes itself. No trailing
newline is added, so stdout is exactly the entry text the house judge
compares.
"""

import sys

TITLE = "The Night Laundromat"

EPISODE_1 = ("Episode 1 - WARMTH: Pip finds a warm coat, a 6:40 ticket "
             "to Harrowgate, and the same coat in the lost box, eleven "
             "years old.")

EPISODE_2 = ("Episode 2 - HARBOR: Pip boards the 6:40; a woman in the "
             "same coat leaves a newspaper, Pip's name circled by a "
             "future date.")

EPISODE_3 = ("Episode 3 - REGISTER: Pip signs the Harrowgate register; "
             "eleven newspapers, the last with Pip's name circled "
             "halfway.")

EPISODE_4 = """Episode 4 - RECKONING
Pip takes the eleventh newspaper off the shelf and walks out into Harrowgate's morning sun. In the light, the pencilled half of Pip's name darkens, letter by letter, until it is whole. The moment the last letter closes, the date beside it changes: the train's future date is today. Pip's ticket stub, kept since the 6:40, turns to dust in Pip's pocket. The paper in Pip's hands is already eleven years old."""

VIEWER = "Viewer: The name is whole. The date is today."
WAY_A = "A: Walk back into the office and write the new date in the register"
WAY_B = "B: Fold the newspaper away and catch the next train out of Harrowgate"

ENTRY = "\n".join([TITLE, EPISODE_1, EPISODE_2, EPISODE_3, EPISODE_4, VIEWER, WAY_A, WAY_B])

def main():
    sys.stdout.write(ENTRY)


if __name__ == "__main__":
    main()
