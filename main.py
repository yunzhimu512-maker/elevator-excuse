import sys
from pathlib import Path

LINE = "I stop between 4 and 5 because that's where the Wi-Fi from 4B still reaches, and I have 12,000 photos to back up."
OUT = Path(__file__).resolve().parent / "output"
print(LINE)
for name in ("entry.txt", "output.txt"):
    try:
        OUT.mkdir(parents=True, exist_ok=True)
        (OUT / name).write_text(LINE + "\n", encoding="utf-8", newline="\n")
    except OSError:
        try:
            Path(name).write_text(LINE + "\n", encoding="utf-8", newline="\n")
        except OSError:
            pass
sys.exit(0)
