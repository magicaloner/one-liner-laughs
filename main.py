"""Write the entry line to the output directory.

Competition: "One-Liner Laughs" on make.fun — a single funny line, at
most 200 characters. An AI judge compares jokes two at a time and the
funniest lines take the pool. The harness runs `python3 main.py` and
reads `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).
"""

import os

LINE = "My smart fridge just emailed me a breakup letter: 'You keep opening me at 2 a.m. looking for answers I don't have.'"
# The joke turns a smart appliance into a tired partner: the fridge is
# the one doing the breaking up, and the 2 a.m. snack-raid is the
# relationship problem. Setup, turn, punchline — in one breath.

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    # Self-check: the entry must be one non-blank line, at most 200 chars.
    assert LINE.strip(), "entry line must not be blank"
    assert "\n" not in LINE.strip(), "entry line must be a single line"
    assert 1 <= len(LINE) <= 200, "entry line must be 1-200 characters"
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
