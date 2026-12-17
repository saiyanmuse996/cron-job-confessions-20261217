"""Cron job confession: five stars, standing ovation, 1,440 times a day."""
from pathlib import Path

LINE = (
    "In my defense, * * * * * looked like five stars, so I gave the "
    "monthly job a standing ovation 1,440 times a day."
)
assert 1 <= len(LINE) <= 140, len(LINE)
assert "\n" not in LINE and LINE.strip() == LINE


def deliver() -> Path:
    folder = Path("/output")
    try:
        folder.mkdir(parents=True, exist_ok=True)
    except OSError:
        folder = Path("output")
        folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    return target


if __name__ == "__main__":
    print(deliver(), len(LINE), LINE)
