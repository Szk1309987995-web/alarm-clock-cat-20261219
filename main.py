"""One Line: The World's Worst Alarm Clock (Wake the Cat).

Writes a single funny one-line take on the world's worst alarm clock
trying to wake the cat to /output/entry.txt (1-280 characters, per the
competition gate).
"""

import os

LINE = (
    "My alarm clock screams like a smoke detector at 6 a.m., and the cat "
    "just opens one eye, sighs, and goes back to sleep \u2014 directly "
    "on my face."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    line = LINE.strip()
    # Self-check against the competition gate: UTF-8 text of 1-280
    # characters, a single line, not only white space.
    assert "\n" not in line, "line must be a single line"
    assert line.strip(), "line must not be blank"
    assert 1 <= len(line) <= 280, f"line must be 1-280 chars, got {len(line)}"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(f"wrote {len(line)}-char line to {out_dir}/entry.txt")


if __name__ == "__main__":
    main()
