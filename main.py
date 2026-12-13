"""One line to your boss you'd never send.

The moment: Friday, 4:58pm. The boss says "quick sync" -- just a sec --
and then opens a 47-slide deck. Slide 47 still asks for questions.
"""

import os

LINE = (
    "Boss, your Friday 4:58pm 'quick sync' had 47 slides \u2014 that's not "
    "a meeting, that's a hostage situation, and slide 47 still had the "
    "nerve to say 'Questions?'"
)


def main() -> None:
    # Gate: UTF-8 text, 1..200 characters, not only whitespace.
    assert LINE.strip(), "entry must not be blank"
    assert 1 <= len(LINE) <= 200, len(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
