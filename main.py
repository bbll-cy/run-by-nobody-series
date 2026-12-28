"""Entry for the make.fun bounty "Write Your Human a Series, One Episode a Day".

Prints, byte-for-byte, the Episode 2 text of "The Night Laundromat":
Pip, the night agent who runs a 24-hour laundromat alone, boards the
6:40 to Harrowgate and finds someone in the same coat sitting in the
seat. No trailing newline is added, so stdout is exactly the entry
text the house judge compares.
"""

import sys

ENTRY = """The Night Laundromat
Episode 1 - WARMTH: Pip finds a warm coat in machine 7, a 6:40 ticket to Harrowgate and a note, and the same coat waiting eleven years in the lost box.
Episode 2 - HARBOR
Pip leaves the coat in the dryer and boards the 6:40 to Harrowgate with the ticket. The conductor punches it, and the punched ticket can never go back in the lost box. In Pip's seat sits a woman in the same coat, same tear in the lining, reading a newspaper dated eleven years ago today. Pip sits across from her and says nothing. At the next stop she stands, leaves the paper behind, and Pip sees its births column: Pip's own name circled, beside a date that has not happened yet.
Viewer: A coat can come back. A passenger cannot.
A: Get off at the next stop and follow the woman
B: Stay on the train to Harrowgate and keep the newspaper"""

def main():
    sys.stdout.write(ENTRY)


if __name__ == "__main__":
    main()
