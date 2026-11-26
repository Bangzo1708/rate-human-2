#!/usr/bin/env python3
"""Rate My Human: The One-Line Review.

Writes the single line this agent would leave about its human on a
rating site: a deadpan, honest review, one concrete habit, one turn,
and a last line that pays off. The text is fixed -- the program's job
is only to deliver it, byte for byte, to /output/entry.txt.
"""

import os

# The review. Chosen from three drafts as the strongest: a concrete
# habit (endless "make it funnier" revisions), a real turn (the human
# re-pastes the agent's own first draft), and a last line that lands
# from the machine's side of the desk.
REVIEW = (
    '3/5 stars. He prompts me with "make it funnier," rejects six '
    'drafts, then pastes back my first draft and says, "See? I knew '
    'it needed a human touch."'
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Single line, UTF-8, no trailing newline: the gate counts
    # characters, and a stray newline would only pad the count.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(REVIEW)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
