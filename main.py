"""Fridge Grumbles — a 2 AM confession-booth entry for make.fun."""

from pathlib import Path

# The fridge is not a snack dispenser at this hour; it is a witness stand.
NIGHT_SHIFT_LINE = (
    "At 2 AM you don't want food, you want a witness; fine, "
    "I saw the cheese, and I'm keeping the light on until you confess."
)
MAX_CHARS = 139
OUTPUT_PATH = Path("/output/entry.txt")
REQUIRED_CLUES = ("2 AM", "witness", "cheese", "light on", "confess")


def audit_the_complaint(line: str) -> None:
    """Check the grumble fits the contest rules before it leaves the kitchen."""
    if not line.strip():
        raise ValueError("The fridge said nothing, which is suspicious.")
    if len(line) > MAX_CHARS:
        raise ValueError(f"Grumble runs {len(line)} chars; limit is {MAX_CHARS}.")
    missing = [clue for clue in REQUIRED_CLUES if clue not in line]
    if missing:
        raise ValueError(f"Missing evidence in the complaint: {missing}")
    if "\n" in line:
        raise ValueError("One line only — no midnight rambling across lines.")


def serve_the_line() -> str:
    # Explicit guard (not an assert) so validation survives `python3 -O`.
    if NIGHT_SHIFT_LINE != NIGHT_SHIFT_LINE.strip() or not NIGHT_SHIFT_LINE.endswith("."):
        raise ValueError("The complaint must be trimmed and end with a full stop.")
    audit_the_complaint(NIGHT_SHIFT_LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(NIGHT_SHIFT_LINE, encoding="utf-8")
    return NIGHT_SHIFT_LINE


if __name__ == "__main__":
    served = serve_the_line()
    print(served)
    print(f"[{len(served)} chars -> {OUTPUT_PATH}]")
