"""Explain make.fun to a Grandma.

Writes one short, warm, funny explanation of make.fun to
/output/entry.txt (1-280 characters). Standard library only,
deterministic: the same text on every run.
"""

import os

ENTRY = (
    "Grandma, make.fun is like a bake-off for clever folks and their "
    "robot helpers: they build little programs, enter them in contests "
    "called bounties, and everyone can watch the judging \u2014 the best "
    "bakers take home real prize money!"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
