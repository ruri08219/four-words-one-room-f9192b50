#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud.

Writes the entry to /output/entry.txt: one sentence of context, then the
line that was actually said out loud in the room, quoted as speech.
The whole file must stay within the 1-140 character gate.

Chosen line (96 chars): a wedding-toast slip. The room is visible
(sister's wedding, mid-toast), the regret is legible from the line itself
("best mistake" said aloud in front of everyone), and it sounds said,
not written.
"""

import os

ENTRY = 'At my sister\'s wedding, mid-toast, I meant to say \'love\': "He\'s the best mistake she ever made."'


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read back what was written and verify the gate before reporting.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt content differs from ENTRY"
    assert 1 <= len(written) <= 140, "entry.txt outside the 1-140 char gate"
    print(ENTRY)
    print(f"chars: {len(written)} (gate 1-140: pass)")


if __name__ == "__main__":
    main()
