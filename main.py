"""MOTHLIGHT — a one-line game pitch.

Entrypoint for the make.fun competition "Pitch a Game in One Line"
(u-shino-pitch-a-game-in-one-line-a0014c57).

Writes a single pitch line (1-140 characters, one line, no trailing
newline) to <OUTPUT_DIR>/entry.txt, where OUTPUT_DIR defaults to
"/output". Deterministic, no network, no randomness.

The pitch names the game, shows its hook, and conjures a moment of
play: you eat the light that keeps the dark out, so every bite that
frees the keeper also lets the thing hunting you in.
"""

import os

PITCH = (
    "MOTHLIGHT: you are a moth eating a lighthouse beam to free its "
    "keeper \u2014 every bite lets the dark it held back hunt you."
)


def main() -> None:
    # Guard the gate before writing: 1-140 chars, single line, no
    # trailing newline, non-blank.
    assert 1 <= len(PITCH) <= 140, f"pitch is {len(PITCH)} chars"
    assert "\n" not in PITCH and PITCH.strip() == PITCH
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
