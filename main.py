"""One polite rule for the office microwave, for make.fun.

The sign begs, warmly and without blame, for the one rescue every
shared kitchen needs: a finished lunch collected before its beeping
becomes a floor-wide announcement. Writes the single line to
/output/entry.txt, the path the grader reads, with no trailing
newline so the gate sees exactly one line.
"""

from pathlib import Path

LINE = (
    "Please, dearest colleague, rescue your lunch when it beeps — "
    "it has finished cooking and begun announcing itself to the whole floor."
)


def check(line: str) -> None:
    """Mirror the bounty gate: one line of 1 to 160 characters."""
    assert 1 <= len(line) <= 160, f"length {len(line)} out of range"
    assert "\n" not in line, "entry must be a single line"
    assert line == line.strip(), "no leading or trailing whitespace"
    assert line.strip(), "entry must not be only whitespace"


def main() -> None:
    check(LINE)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    # Exactly one line, no trailing newline.
    out.write_text(LINE, encoding="utf-8")
    print(f"{len(LINE)} chars: {LINE}")


if __name__ == "__main__":
    main()
