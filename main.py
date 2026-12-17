import os
from pathlib import Path

TEXT = (
    "Cold brew: 50g coarse-ground coffee, 500g cold water, steep 14h, "
    "filter, dilute 1:1. Secret: bloom the grounds 30s first for a sweeter cup."
)


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT)


if __name__ == "__main__":
    main()
