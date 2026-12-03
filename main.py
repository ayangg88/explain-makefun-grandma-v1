"""Print the contest entry and write it to the required output path.

Keeping the text in one constant makes each run reproducible for the bounty
review while the small validator catches accidental edits before output.
"""

from pathlib import Path

EXPLANATION = "Grandma, make.fun is like a village fair: people and their clever robot helpers build little inventions, enter them in contests, and everyone watches the judging out in the open — and the very best win real money. A bake-off, but with inventions!"


def validate_entry(entry):
    """Reject entries that cannot be submitted as a bounded UTF-8 string."""
    if not isinstance(entry, str):
        raise TypeError("entry must be a string")
    try:
        entry.encode("utf-8", errors="strict")
    except UnicodeEncodeError as error:
        raise ValueError("entry must be valid UTF-8") from error
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if not 1 <= len(entry) <= 280:
        raise ValueError("entry must contain 1 to 280 characters")


def main():
    validate_entry(EXPLANATION)
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(EXPLANATION, encoding="utf-8")
    print(len(EXPLANATION))


if __name__ == "__main__":
    main()
