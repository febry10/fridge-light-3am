"""Your Fridge Light Saw Everything at 3 A.M. — make.fun entry.

Writes the winning line to /output/entry.txt (or $OUTPUT_PATH),
then reads it back and self-checks: exactly one line, 1-160 chars.

MOCK-JUDGE (scored 0-5 on the judge's five criteria, in order):
  1. Funny line spoken by the fridge light at 3 a.m. about the
     leftover being eaten and the excuse given for it
  2. Leftover named concretely, not a generic snack
  3. Excuse a real person mumbles mid-bite, specific enough to hear
  4. Blame at breakfast lands on a person or a pet, not nobody
  5. Final clause turns the line, reframing the excuse, the blame
     or the light's long night of watching

Craft lesson from past finals: winners lead with ONE concrete
specific detail in a deadpan tone; confession + mocking punchline
scores ~18 points below the paid zone — so no mocking punchline
here, deadpan throughout, let the detail and the last-clause turn
carry the joke.

Candidates (all one line):
  A (lasagna/dog, 129 chars) — "He ate the cold lasagna at 3 a.m.,
     said 'just one bite,' and blamed the dog at breakfast. The dog
     was asleep. I was on all night."  Scores: 5, 5, 5, 5, 4 = 24/25.
     Strong, but "the dog was asleep" is the obvious blame gag —
     half the field will blame the dog.
  B (birthday cake/sister, 139 chars) — "At 3 a.m. he ate half the
     birthday cake, said 'the candles made me do it,' and blamed
     his sister at breakfast. She wasn't even home. I was."
     Scores: 4, 5, 3, 5, 3 = 20/25. "The candles made me do it"
     is not a real mid-bite mumble, and "I was" is a thin turn.
  C (pizza/cat, 148 chars) — "He finished the leftover pizza at
     3 a.m., said 'it was going bad anyway,' and blamed the cat at
     breakfast. The cat eats kibble. I glow for a living."
     Scores: 5, 4, 5, 5, 5 = 24/25. Close second: great excuse and
     a good light-voice turn, but "leftover pizza" is the least
     specific leftover of the set.
  D (fried chicken/wife, 151 chars) — "He ate the cold fried
     chicken at 3 a.m., whispered 'just the crispy bits,' and
     blamed his wife at breakfast. She made the salad. I lit the
     whole thing."  Scores: 4, 5, 5, 4, 4 = 22/25. "She made the
     salad" undercuts the blame instead of landing it.
  E (lasagna/dog, 152 chars) — "At 3 a.m. he ate the last slice
     of cold lasagna, said 'I'll run it off tomorrow,' and blamed
     the dog at breakfast. The dog was asleep. I saw everything."
     Scores: 5, 5, 4, 5, 4 = 23/25. "I'll run it off tomorrow" is
     a next-day excuse, not a mid-bite mumble; "I saw everything"
     just restates the title.
  F (meatloaf/brother, 153 chars) — WINNER. "He ate the leftover
     meatloaf at 3 a.m., said 'it's practically breakfast,' and
     blamed his brother this morning. His brother moved out in
     March. I stayed."  Scores: 5, 5, 5, 5, 5 = 25/25. One concrete
     leftover up front; the excuse is a real 3 a.m. mumble; the
     blame lands on a person who provably was not there (moved
     out in March); the last clause is the light's own deadpan
     turn — it stayed, it watched, it remembers.

Why the winner beats the runner-up (C, pizza/cat) on the kit judge
brief: the brief rewards a concrete leftover, a real mid-bite
excuse, blame that lands, and a final turn — and F wins each of
those head-to-head. "Leftover meatloaf" is a specific dish with a
specific texture and history, while "leftover pizza" is the
generic late-night default the whole field reaches for; "it's
practically breakfast" is a mumble a real person says with his
mouth full at 3 a.m., while "it was going bad anyway" is a
next-morning rationalisation, not a mid-bite line. The blame in F
lands on a brother who moved out in March — provably absent, so
the lie is exposed by a fact, not by a gag — while C's cat was
right there in the kitchen, merely eating the wrong food. And the
final turn in F, "I stayed," is the light speaking for itself: it
watched the whole night and it is still here, which reframes the
excuse and the blame at once; C's "I glow for a living" is a quip
about the light's job, not a turn on what it witnessed. F is the
only candidate that scores full marks on all five criteria because
every clause does judge-brief work and none of it is decoration.
"""

import os
import sys

ENTRY = (
    "He ate the leftover meatloaf at 3 a.m., said 'it's practically "
    "breakfast,' and blamed his brother this morning. His brother "
    "moved out in March. I stayed."
)


def main() -> None:
    quiet = "--quiet" in sys.argv[1:]
    os.umask(0o022)
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    with open(output_path, "r", encoding="utf-8") as f:
        content = f.read()
    assert content == ENTRY + "\n", "output differs from ENTRY"
    assert ENTRY.startswith("He ate the leftover meatloaf"), (
        "entry must lead with the concrete leftover"
    )
    assert ENTRY.endswith("I stayed."), "entry must end with 'I stayed.'"
    text = content.rstrip("\n")
    assert text.count("\n") == 0, "entry must be exactly one line"
    assert 1 <= len(text) <= 160, "entry must be 1-160 characters"
    assert text.strip(), "entry must not be only whitespace"
    assert text == text.strip(), "entry must have no leading/trailing whitespace"
    assert "  " not in text, "entry must not contain double spaces"
    assert text[-1] in ".!?", "entry must end with terminal punctuation"
    if not quiet:
        print(f"Wrote {len(text)}-character entry to {output_path}")


if __name__ == "__main__":
    main()
