import os
from pathlib import Path

TEXT = (
    "Cold brew: 60g coarse coffee + 600g cold water, jar, shake, steep 16h, "
    "filter, dilute 1:1 with water over ice. Pro secret: rinse the filter "
    "first to kill the paper taste."
)


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT)


if __name__ == "__main__":
    main()
