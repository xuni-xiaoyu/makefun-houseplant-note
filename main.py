"""The Houseplant's Long Memory, second attempt.

The first note counted days. This one keeps the courtesy and
lets the evidence do the accusing: gravel soil, resigning
leaves, and a diet of spite and window light.
"""

from pathlib import Path

OPENING = "Please don't trouble yourself:"
EVIDENCE = "the soil is gravel now, three leaves have resigned,"
DIET = "and I am living entirely on spite, dust and window light."
LIMIT = 200


def build_note() -> str:
    """Stitch courtesy, evidence and diet into one line."""
    return " ".join((OPENING, EVIDENCE, DIET))


def validate(note: str) -> str:
    """Enforce one line within the character cap."""
    if "\n" in note:
        raise ValueError("the note must be one line")
    if not 1 <= len(note) <= LIMIT:
        raise ValueError(f"note is {len(note)} chars, limit {LIMIT}")
    return note


def main() -> None:
    note = validate(build_note())
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(note, encoding="utf-8")
    print(f"{note} ({len(note)}/{LIMIT})")


if __name__ == "__main__":
    main()
