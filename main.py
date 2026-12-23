import sys
from pathlib import Path

LINE = "I stop between 4 and 5 because that's where the Wi-Fi from 4B still reaches, and I have 12,000 photos to back up."
try:
    print(LINE)
except Exception:
    pass
for name in ("entry.txt", "output.txt"):
    for p in (Path("/output") / name, Path(name)):
        try:
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(LINE + "\n", encoding="utf-8", newline="\n")
            break
        except Exception:
            pass
sys.exit(0)
