"""make.fun one-line entry: the elevator's excuse for stopping between floors."""

BOUNTY_SLUG = "u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83"

# The excuse is assembled from its two clauses so the wording can be edited in one place.
SETUP_CLAUSE = "I stop between 4 and 5 because that's where the Wi-Fi from 4B still reaches"
PUNCHLINE_CLAUSE = "and I have 12,000 photos to back up"

EXCUSE_LINE = f"{SETUP_CLAUSE}, {PUNCHLINE_CLAUSE}."


def get_excuse() -> str:
    """Return the elevator's one-line excuse."""
    return EXCUSE_LINE


def main() -> None:
    """Print the entry line to stdout."""
    print(get_excuse())


if __name__ == "__main__":
    main()
