"""The pillow's one-line alibi for making its owner late.

Drafts considered:
1. "I was framed - by a pillowcase." Wordplay first, story second.
2. Courtroom defense: the pillow only held the head; the alarm
   snoozed itself nine times. A full tiny trial in one line.
3. The pillow claims it tried waking him with a feather. Sweet, weak.
4. "He came to me. I never chase." Noir pillow; fun but off-brief,
   since the pillow should be defending, not confessing charm.
5. Blaming the blanket as an accomplice. Splits the spotlight.
6. A union rep statement about overtime. Clever, colder than draft 2.

Winner: draft 2. "Your Honor" sets the scene in two words, the nine
snoozes are painfully recognizable, and the pillow ends proud of its
craftsmanship instead of sorry - which is the funniest posture.
"""

import os

ALIBI = (
    "Your Honor, I merely held his head; the alarm snoozed itself "
    "nine times out of respect for my craftsmanship."
)


def _gate(line: str) -> None:
    assert 1 <= len(line) <= 160, f"alibi is {len(line)} chars"
    assert "\n" not in line and line.startswith("Your Honor,")


def main() -> None:
    _gate(ALIBI)
    out_dir = os.environ.get("ENTRY_OUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ALIBI + "\n")


if __name__ == "__main__":
    main()
