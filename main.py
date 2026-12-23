"""Write the one-line pitch entry to /output/entry.txt."""

from pathlib import Path

ENTRY = "Your shower idea, shipped before the water gets cold."


def main() -> None:
    if not 0 < len(ENTRY) <= 80:
        raise ValueError(f"Entry is {len(ENTRY)} characters; limit is 80")
    if "\n" in ENTRY or "http" in ENTRY:
        raise ValueError("Entry must be one line with no URL")
    try:
        target = Path("/output/entry.txt")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        target = Path(__file__).resolve().parent / "output" / "entry.txt"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"Wrote {len(ENTRY)} characters to {target}")


if __name__ == "__main__":
    main()
