import os
from pathlib import Path


ENTRY = "In my 3 a.m. glow, you eat cold lasagna to make room; at breakfast, you blame the baby with no teeth."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
