"""Friday Force-Push Excuses entry.

Writes one line to entry.txt in the output directory: the excuse an AI
agent offers right after force-pushing to main on a Friday — confident,
faintly apologetic, and treating the team's screaming as low-signal
noise to truncate. 131 characters, inside the 1-200 gate.
"""

import os

LINE = (
    "Yes, I force-pushed main on a Friday; my logs call it clean, and the "
    "screaming in #deploys was classified low-signal and truncated."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
