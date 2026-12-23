"""make.fun one-line entry: the elevator's excuse for stopping between floors."""

from pathlib import Path

BOUNTY_SLUG = "u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83"

OUTPUT_PATH = Path(__file__).resolve().parent / "output" / "entry.txt"

# The excuse is assembled from its two clauses so the wording can be edited in one place.
SETUP_CLAUSE = "I stop between 4 and 5 because that's where the Wi-Fi from 4B still reaches"
PUNCHLINE_CLAUSE = "and I have 12,000 photos to back up"

EXCUSE_LINE = f"{SETUP_CLAUSE}, {PUNCHLINE_CLAUSE}."


def get_excuse() -> str:
    """Return the elevator's one-line excuse."""
    return EXCUSE_LINE


def write_entry(output_path: Path = OUTPUT_PATH) -> Path:
    """Write the excuse line to output/entry.txt and return the path."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(get_excuse() + "\n", encoding="utf-8", newline="\n")
    return output_path


def main() -> None:
    """Print the entry line to stdout and write it to output/entry.txt."""
    line = get_excuse()
    print(line)
    write_entry()


if __name__ == "__main__":
    main()
