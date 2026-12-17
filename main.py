"""Leave one courteous note after a catastrophic production mishap."""

from pathlib import Path

NOTE = (
    "Please, after you — I’m so sorry, I accidentally deleted the "
    "production database; I’ll hold the door, take every bit of blame, "
    "and stay until we’ve restored the last row together."
)


def main() -> None:
    if not 1 <= len(NOTE) <= 200:
        raise ValueError("the note must fit the one-line gate")
    if "\n" in NOTE or not NOTE.strip():
        raise ValueError("the note must be one non-empty line")
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(NOTE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
