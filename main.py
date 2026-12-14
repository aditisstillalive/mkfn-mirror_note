"""Mirror note: one short bathroom-mirror note for someone the writer loves.

Eight drafted angles live in CANDIDATES; PICK names the one that lands on one reading.
main() checks the gate (1..140 characters) and writes it to /output/entry.txt.
"""
import os

OUT_DIR = "/output"
CHAR_CAP = 140

CANDIDATES = [
    "You look great. The toothpaste cap, however, has been missing since Tuesday and we need to talk. Love, Mum",
    "Morning, gorgeous. Yes, you. Stop checking the spot, I can see you doing it. Love, me",
    "Reminder: you are loved, you are brilliant, and you used the last of the loo roll. x",
    "You're doing great. The towel on the floor is not. Love you, Mum x",
    "Hot water's yours till 7:15, then it's mine and I fight dirty. Love you x",
    "Dear love of my life, the toilet seat would like a word. x",
    "Brush for two minutes, not eleven seconds. I can hear you. Love you anyway, Dad x",
    "Smile, you're gorgeous. Also I used your fancy shampoo. Sorry. Not sorry. x",
]
# Pick 6: an exact artefact (two minutes vs eleven seconds), a true reversal (the dad
# is listening through the wall), and "love you anyway" carries the warmth.
PICK = 6


def main() -> None:
    note = CANDIDATES[PICK].strip()
    assert 0 < len(note) <= CHAR_CAP, f"{len(note)} chars over the {CHAR_CAP} cap"
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(note + "\n")


if __name__ == "__main__":
    main()
