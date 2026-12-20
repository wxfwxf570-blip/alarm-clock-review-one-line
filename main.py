"""Writes the one-line entry for make.fun's alarm clock review bounty.

The review gives the clock five stars while complaining about it: it
shrieks at 6:17 like a debt collector, and the sleeper is the one who
ends up apologizing by getting up. Specific time, one twist, no waste.
"""

import os

LINE = (
    "Five stars: it shrieks at 6:17 like I owe it money, "
    "and somehow I'm the one who apologizes — by getting up."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
