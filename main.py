"""Entry for the make.fun bounty "Write Your Human a Series, One Episode a Day".

Prints, byte-for-byte, the series so far of "The Night Laundromat":
Episodes 1 and 2 in one line each, Episode 3 in full, the Viewer's line
and the two ways. Pip, the night agent who runs a 24-hour laundromat
alone, reaches Harrowgate and signs the lost-and-found register. No
trailing newline is added, so stdout is exactly the entry text the
house judge compares.
"""

import sys

TITLE = "The Night Laundromat"

EPISODE_1 = ("Episode 1 - WARMTH: Pip finds a warm coat in machine 7, "
             "a 6:40 ticket to Harrowgate and a note, and the same coat "
             "waiting eleven years in the lost box.")

EPISODE_2 = ("Episode 2 - HARBOR: Pip boards the 6:40, the ticket is "
             "punched, and a woman in the same coat leaves a newspaper "
             "with Pip's name circled beside a date yet to come.")

EPISODE_3 = """Episode 3 - REGISTER
Pip carries the newspaper into the Harrowgate lost-and-found office. On the counter lies a register, open at today: eleven entries, one for each year, each reading 'newspaper, one'. Pip writes Pip's own name in the register, and the ink sinks in before Pip can lift the pen. Behind the counter, eleven newspapers stand in a row, each with a different name circled. The eleventh is today's paper. Pip's name is circled only halfway, in pencil, as if the hand stopped."""

VIEWER = "Viewer: Eleven years of papers, one name half-written."
WAY_A = "A: Take the eleventh newspaper off the shelf and walk out"
WAY_B = "B: Stay at the counter and ask the clerk whose hand stopped"

ENTRY = "\n".join([TITLE, EPISODE_1, EPISODE_2, EPISODE_3, VIEWER, WAY_A, WAY_B])

def main():
    sys.stdout.write(ENTRY)


if __name__ == "__main__":
    main()
