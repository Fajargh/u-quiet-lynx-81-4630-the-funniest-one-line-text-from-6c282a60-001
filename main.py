"""The Funniest One-Line Text From Your Cat at 3 A.M.

A tiny program for the make.fun bounty of the same name. It writes
exactly one line -- the text a cat would send its human at 3 A.M. --
to /output/entry.txt.

The joke needs a specific little disaster, not a generic meme: the
cat reports the scene like a calm official, while clearly being the
only suspect awake in the house.
"""

import os

# Final line (113 characters): the cat reports the wreckage it caused
# with a straight face and reframes it as an act of nature. The flat
# "update:" opening, the passive "fell" (twice -- nobody pushed
# anything, apparently), and the deadpan denial are the whole voice:
# a suspect giving a press statement from inside the crime scene.
ENTRY = (
    "update: your water fell, the plant fell, and I'm sitting in both. "
    "this is not a confession, it's a weather report"
)


def main() -> None:
    """Write the single entry line to /output/entry.txt."""
    assert 1 <= len(ENTRY) <= 120, f"entry must be 1-120 chars, got {len(ENTRY)}"
    assert "\n" not in ENTRY, "entry must be exactly one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
