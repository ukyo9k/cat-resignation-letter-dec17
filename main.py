"""Write the cat's one-line resignation letter to /output/entry.txt.

Drafting notes (round 1 -- candidates, judged against the brief:
formal resignation register played straight, sharpest surprising turn,
real cat-owner frictions, originality over stock nap/box/knock jokes):

A. Grievance list: "Dear Management, I resign: my contract promised
   adoration; affection is by appointment, breakfast requires dawn
   screaming, and my toilet is a tray you forget."
   -> Three listed frictions and "affection is by appointment" is a
      fresh phrase, but a list of complaints is the expected shape;
      no single surprising turn.
B. Red-dot betrayal: "Dear Management, I resign effective immediately
   upon learning the red dot was not a promotion, merely you,
   conducting my performance review by laser."
   -> Original angle, but it skips the feeding/litter/6 a.m.
      frictions the brief rewards, and "performance review by laser"
      needs a beat to parse.
C. Severance terms: "Please accept my resignation and my severance
   terms: one warm laundry basket, the good chair, and no further
   questions about the 3 a.m. hallway sprints."
   -> "Severance terms" is a nice formal frame and hallway sprints
      (zoomies) ring true, but laundry basket / good chair drift
      toward stock cat territory.
D. Handover notes: "Dear Management, I resign effective Friday; my
   handover notes are in the litter tray, beside every 6 a.m.
   breakfast request you slept through."
   -> Formal memo voice, a genuine turn (the notes' location), and
      two named frictions -- litter duty and the dawn feeding
      yowl -- in one image. Current frontrunner; refine in round 2.
E. Guest introduction: "I tender two weeks' notice, during which I
   shall continue ignoring you professionally; thereafter, please
   stop telling guests I 'actually love people.'"
   -> Deadpan and relatable (ignored affection), but the joke is
      about the human's social lie more than the job of living
      together, and it has no feeding/litter friction.

Round 1 pick: D, for the turn plus two brief-named frictions.

Round 2 -- refining D:
- "please accept my resignation" is the most formal register, but
  it costs two extra words over "I resign" and forces dropping
  "breakfast"; the explicit feeding friction is worth more than
  the extra formality, and "Dear Management" already sets the
  memo voice. Keep "I resign" + "breakfast".
- "are in the litter tray" -> "are filed in the litter box":
  "filed" extends the office metaphor and "box" quietly puns on
  a filing box; "litter box" is also the phrase owners actually
  use, so it lands faster than "tray".
- "effective Friday" stays over "effective immediately": a cat
  politely giving notice until Friday is funnier and more formal
  than storming out, and the weekday specificity feels like a
  real note on the counter.
- Ending "you slept through" stays: it assigns fault to the
  human, which is the sting. Ending on "request" alone is flat.

Round 3 -- final read-aloud: "beside" over "alongside" (shorter,
same image); the notes filed beside the slept-through requests
keeps one consistent metaphor -- everything the cat ever submitted
ended up in the same box. 147 characters, 24 words, one line.
Locked.
"""

import os

ENTRY = (
    "Dear Management, I resign effective Friday; my handover notes "
    "are filed in the litter box, beside every 6 a.m. breakfast "
    "request you slept through."
)


def main() -> None:
    candidates = ["/output", os.path.join(os.getcwd(), "output")]
    for out_dir in candidates:
        try:
            os.makedirs(out_dir, exist_ok=True)
            with open(
                os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8"
            ) as f:
                f.write(ENTRY)
            return
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()
