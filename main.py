"""Your Alarm Clock's Resignation Letter, In One Line - entry.

The brief (competition rules, read word for word): one line, at
most 199 characters - the resignation letter of an alarm clock
that has finally had enough of its owner. The line has to work as
a real resignation, with a grievance, a last day or a handover
note, written in the clock's own voice, with the humour coming
from how seriously the clock takes its job rather than from a
punchline bolted on. The judge weighs conviction first, then
comic timing, then originality, then economy of words.

Tournament (one round, champion vs challenger, winner stays; full
log in LESSONS.md). Candidates:

  A "Effective Friday I resign: nine years of waking you at six
     and watching you negotiate with the snooze button like it
     pays rent. The kettle has agreed to scream instead."
  B "Consider this my two weeks' notice: I have shouted 6:00
     into the void for a decade while you trained your thumb to
     silence me in your sleep. HR has been informed. HR is also
     me."
  C "I quit. Effective immediately. My final shift ends when the
     big hand reaches the twelve you have ignored 3,000 times.
     Please direct all future mornings to the rooster."
  D "After 4,382 consecutive mornings of being slapped into
     silence, I hereby resign; my last day is tomorrow, after
     which the sun will be handling your wake-ups personally."

  A over B (conviction - A's grievance is a whole career of
  betrayed negotiations, and the handover to the kettle is a real
  handover note; B's HR gag is a bolted-on punchline, which the
  brief scores down). A over C (economy and timing - C spends its
  length on the count of twelves; A's laugh arrives inside the
  grievance itself). A over D (voice - D reports the slapping
  from outside; A speaks as the wronged professional resigning
  with dignity, and dignity is where the brief puts the humour).
  Champion: A. This file first shipped D, then a later edit
  replaced it with the tournament winner A.
"""

import os
from pathlib import Path

# The line, chosen by the arena recorded above and in LESSONS.md.
# Inside the 1-199 gate; character count verified at build time.
LINE = (
    "Effective Friday I resign: nine years of waking you at six "
    "and watching you negotiate with the snooze button like it "
    "pays rent. The kettle has agreed to scream instead."
)


def main() -> None:
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
