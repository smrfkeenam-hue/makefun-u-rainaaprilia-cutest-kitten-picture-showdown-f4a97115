"""Cutest Kitten Picture Showdown entry.

Copies the shipped entry.png (a tiny orange tabby kitten reaching one paw
toward a floating soap bubble) into the grader's output directory.
"""

import os
from pathlib import Path


def main() -> None:
    source = Path(__file__).resolve().parent / "entry.png"
    data = source.read_bytes()
    if not data:
        raise SystemExit(f"shipped image is empty: {source}")
    output_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    output_dir.mkdir(parents=True, exist_ok=True)
    # Write the exact shipped bytes; never delete or clear the output dir.
    (output_dir / "entry.png").write_bytes(data)


if __name__ == "__main__":
    main()
