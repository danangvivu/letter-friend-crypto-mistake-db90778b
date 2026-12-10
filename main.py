#!/usr/bin/env python3
"""Write the Letter a Friend Needs After Their First Crypto Mistake.

Writes one short, warm letter (691 chars, within the 1-700 char gate in
RULES.txt) to /output/entry.txt.

Quality gate (see ~/workspace/makefun/improvement-notes.md):
- Lesson 191: the second beat adds an element the premise does NOT
  imply -- the friend must tell his sister himself before the group
  chat does. The loss alone only completes the premise's logic
  ("bought a tip, sold at a loss"); the confession to a named person
  is the new beat, and its social price is NEW, not the premise restated.
- Lesson 202: the final beat is a visible human action IN the scene
  with a social price seen at once -- telling his sister tonight, and
  showing the writer a screenshot on Friday. Money lost off-scene does
  not count; this ending shows the friend acting and paying in-scene.
- Lesson 206: the final beat answers WHO pays (Minh, and his sister
  hearing it from him), HOW MUCH (a countable $240 lost, $160 left),
  WHEN (tonight; the screenshot on Friday).
- Lesson 207: a full scene, not a premise -- 2 a.m. messages, down 60%
  by breakfast, sold before lunch -- with a second beat and a named
  person (his sister) paying attention.
- Judge brief (RULES.txt): one honest lesson only ("never buy anything
  you can't explain in one sentence to someone who doesn't care about
  crypto"), earned by the writer's own 2021 mistake ("I did the same"),
  encouragement without flattery ("You lost money, not your judgment"),
  plain spoken, no lecture, no list of tips, no market explainer.
"""

import os

LETTER = (
    "Minh,\n"
    "\n"
    "I got your 2 a.m. messages \u2014 $400 into a coin a group chat "
    "promised would 10x, down 60% by breakfast, sold before lunch. "
    "$240 gone. That sick feeling is real, and it means you care "
    "about money you worked for.\n"
    "\n"
    "I did the same in 2021, $150 on a coin I couldn't even pronounce. "
    "The one thing I kept: never buy anything you can't explain in one "
    "sentence to someone who doesn't care about crypto. If you can't "
    "say it plain, you don't understand it, you're just hoping.\n"
    "\n"
    "The $240 is tuition, not a verdict. Tonight, tell your sister "
    "yourself, before the group chat does. Then put the $160 that's "
    "left somewhere boring, and show me the screenshot on Friday. You "
    "lost money, not your judgment."
)

MIN_CHARS = 1
MAX_CHARS = 700
OUTPUT_PATH = "/output/entry.txt"


def validate(text: str) -> str:
    """Check the entry against the gate in RULES.txt before writing."""
    if not text.strip():
        raise ValueError("entry must not be blank or only whitespace")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} chars, must be {MIN_CHARS}-{MAX_CHARS}"
        )
    text.encode("utf-8")  # raises UnicodeEncodeError if not encodable
    return text


def main() -> None:
    text = validate(LETTER)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {OUTPUT_PATH}: {len(text)} chars")


if __name__ == "__main__":
    main()
