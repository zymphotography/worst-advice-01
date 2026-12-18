"""Emit the one-line entry for the worst-advice contest."""

from pathlib import Path

LINE = (
    "\u201cJust put it somewhere safe.\u201d "
    "My passport is now so safe that even I can't find it, "
    "three years running."
)


def emit() -> None:
    target = Path("/output")
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE, flush=True)


if __name__ == "__main__":
    emit()
