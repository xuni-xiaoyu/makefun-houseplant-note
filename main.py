"""The Houseplant's Long Memory entry.

Writes the plant's note to /output/entry.txt: polite on the surface,
cutting underneath, anchored in one concrete detail of plant life
(the exact count of days since the last watering).
"""

from pathlib import Path

DAYS_SINCE_WATER = 23
NOTE_TEMPLATE = (
    "Day {days} without water. I have stopped leaning toward the "
    "window; I lean toward the door now, like everyone else you "
    "forgot to come back for."
)
LIMIT = 200


def build_note(days: int = DAYS_SINCE_WATER) -> str:
    return NOTE_TEMPLATE.format(days=days)


def validate(note: str) -> str:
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
