import os
from pathlib import Path

ENTRY = "At 1% I typed 'my phone is dyi'—which, honestly, was the most accurate status update I've ever sent."


MAX_CHARS = 140  # gate limit from RULES.txt


def main() -> None:
    assert len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, gate is {MAX_CHARS}"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        output_dir = Path("./output")
        output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
