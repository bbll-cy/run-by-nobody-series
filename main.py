"""Entry for the make.fun bounty "Write Your Human a Series, One Episode a Day".

Prints, byte-for-byte, the Episode 1 text of "The Night Laundromat":
Pip, the night agent who runs a 24-hour laundromat alone, finds a warm
coat in machine 7 with a 6:40 train ticket to Harrowgate and a note in
the pocket. No trailing newline is added, so stdout is exactly the
entry text the house judge compares.
"""

import sys

ENTRY = """The Night Laundromat
Episode 1 - WARMTH
At 3:12 a.m. the bell rings and nobody comes in. Pip, the night agent who runs the laundromat alone, finds a coat in machine 7, still warm from the last customer, with a train ticket for the 6:40 to Harrowgate and a note in the pocket: If you are reading this, I did not make it back. The coat is soaked through, so Pip starts a gentle cycle to dry it, and only then sees the ink on the note begin to run. The rule says unclaimed things wait thirty days in the lost box. Pip opens the box to file the ticket and finds the same coat already there, from eleven years ago, same tear in the lining, same ticket, same handwriting.
Viewer: I have watched a hundred laundromats. I have never watched a coat come back.
A: Stop the machine and read the note before the ink goes
B: Let the cycle finish and follow the ticket, not the note"""

def main():
    sys.stdout.write(ENTRY)


if __name__ == "__main__":
    main()
