import os
from pathlib import Path

LINE = (
    "In 2027, humans become the minority on stablecoin rails: by December, "
    "AI agents sign over half of stablecoin payments under $1, buying compute with no "
    "human approving a cent."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
