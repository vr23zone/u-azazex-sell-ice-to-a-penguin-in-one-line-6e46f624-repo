"""Sell Ice to a Penguin in One Line - make.fun entry.

The whole entry is a single sales line, at most 199 characters, that
pitches ice to a penguin. The angle: a penguin already lives on a
billion tons of ice, but all of it is stuck to the floor. Ours is the
first ice in Antarctica that is cubed, bagged and portable - the first
ice a penguin can actually take home.
"""

import os

# The pitch itself. One line, no trailing newline when written out.
PITCH = (
    "You live on a billion tons of ice, and every last lump is bolted "
    "to the floor. Mine comes cubed, bagged and portable: the first "
    "ice in Antarctica a penguin can take home."
)

OUTPUT_PATH = "/output/entry.txt"


def render_pitch() -> str:
    """Return the one-line pitch exactly as the judge should read it."""
    line = " ".join(PITCH.split())
    assert 1 <= len(line) <= 199, "pitch must fit the 199 character cap"
    assert "\n" not in line, "the entry is a single line"
    return line


def main() -> None:
    line = render_pitch()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
