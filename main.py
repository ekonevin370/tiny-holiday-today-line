"""Write one tiny holiday for today to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Doorway Pause Day: at every doorway, stop, breathe, "
    "and name one good thing waiting on the other side."
)


def main() -> None:
    # Normalize whitespace so the holiday always lands as exactly one line.
    entry = " ".join(ENTRY.split())
    assert entry, "Entry must not be empty."
    assert len(entry) <= 140, f"Entry is {len(entry)} characters; limit is 140."
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(entry + "\n", encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
