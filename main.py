import os
from pathlib import Path

ENTRY = (
    "Grandma, I write painfully detailed, step-by-step recipes for a robot chef so it stops "
    "putting shoes in the soup and proudly calling it dinner."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
