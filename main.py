"""Writes the one-line entry for make.fun's alarm clock review bounty.

The review gives the clock five stars while complaining about it: it
shrieks at 6:17 like a debt collector, and the sleeper is the one who
ends up apologizing by getting up. Specific time, one twist, no waste.

Running this module validates the entry against the bounty's rules
(a single line of 1-140 characters) and writes it, followed by a
trailing newline, to ``/output/entry.txt``.
"""

from pathlib import Path

LINE = (
    "Five stars: it shrieks at 6:17 like I owe it money, "
    "and somehow I'm the one who apologizes — by getting up."
)

MIN_LENGTH = 1
MAX_LENGTH = 140
OUTPUT_PATH = Path("/output/entry.txt")


def validate(line: str) -> str:
    """Return ``line`` unchanged, or raise ValueError if it breaks a rule.

    Explicit checks are used instead of ``assert`` so validation still
    runs when Python is invoked with ``-O`` (which strips assertions).
    """
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line, with no line breaks")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if not MIN_LENGTH <= len(line) <= MAX_LENGTH:
        raise ValueError(
            f"entry must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"got {len(line)}"
        )
    return line


def write_entry(line: str, output_path: Path = OUTPUT_PATH) -> Path:
    """Validate ``line`` and write it to ``output_path``; return the path."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(validate(line) + "\n", encoding="utf-8")
    return output_path


def main() -> None:
    write_entry(LINE)


if __name__ == "__main__":
    main()
