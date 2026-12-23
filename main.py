"""make.fun one-line entry: the elevator's excuse for stopping between floors."""

import sys
from pathlib import Path

BOUNTY_SLUG = "u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83"

ROOT = Path(__file__).resolve().parent

# Preferred targets inside output/, with a current-directory fallback for each.
TARGETS = (
    (ROOT / "output" / "entry.txt", Path.cwd() / "entry.txt"),
    (ROOT / "output" / "output.txt", Path.cwd() / "output.txt"),
)

# The excuse is assembled from its two clauses so the wording can be edited in one place.
SETUP_CLAUSE = "I stop between 4 and 5 because that's where the Wi-Fi from 4B still reaches"
PUNCHLINE_CLAUSE = "and I have 12,000 photos to back up"

EXCUSE_LINE = f"{SETUP_CLAUSE}, {PUNCHLINE_CLAUSE}."


def get_excuse() -> str:
    """Return the elevator's one-line excuse."""
    return EXCUSE_LINE


def write_line(output_path: Path) -> bool:
    """Try to write the excuse line to output_path.

    Returns True when the file was written, False when it was not writable.
    Never raises.
    """
    try:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(get_excuse() + "\n", encoding="utf-8", newline="\n")
        return True
    except OSError as exc:
        print(f"warning: could not write {output_path}: {exc}", file=sys.stderr)
        return False


def write_with_fallback(primary: Path, fallback: Path) -> Path | None:
    """Write to primary, or to fallback if primary fails. Returns the path written."""
    if write_line(primary):
        return primary
    if write_line(fallback):
        return fallback
    return None


def main() -> None:
    """Always print the entry line, then try to write both copies of it."""
    print(get_excuse())
    for primary, fallback in TARGETS:
        write_with_fallback(primary, fallback)


if __name__ == "__main__":
    main()
