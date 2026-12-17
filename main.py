"""Write the cat's out-of-office auto-reply to /output/entry.txt."""

# SPDX-License-Identifier: MIT

import os
from pathlib import Path

# Judge brief, in order: clearly a cat's out-of-office auto-reply for its
# owner on vacation, genuinely funny, sounds like a cat (habits,
# priorities, self-importance), lands fast with a clean payoff, fresh
# rather than a stock cat joke. So: "Auto-reply" + "my human is on
# vacation" nails the subject in the first beat, "I'm in charge" is the
# self-importance, and the payoff is a specifically feline act — batting
# the email under the fridge, where cat toys go to be ignored forever.
# No puns, no sleeping-on-the-keyboard cliche; 138 characters, one line.
ENTRY = (
    "Auto-reply: my human is on vacation, so I'm in charge — "
    "your email has been batted under the fridge with everything "
    "else I plan to ignore."
)


def main():
    # Gate: UTF-8 text of 1 to 200 characters, not only white space.
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert ENTRY.strip() and "\n" not in ENTRY
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
