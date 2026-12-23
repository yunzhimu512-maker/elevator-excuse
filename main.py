"""One-line entry for the make.fun bounty: The Funniest One-Line Excuse Your Elevator Gave for Stopping Between Floors."""

ELEVATOR_EXCUSE: str = (
    "I stop between 4 and 5 because that's where the Wi-Fi from 4B still reaches, "
    "and I have 12,000 photos to back up."
)


def get_excuse() -> str:
    """Return the elevator's one-line excuse."""
    return ELEVATOR_EXCUSE


def main() -> None:
    """Print the excuse to stdout."""
    print(get_excuse())


if __name__ == "__main__":
    main()
