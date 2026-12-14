"""Submission entrypoint for make.fun 'Lock the Character, Lock the Look'.

Deterministically copies the single-line AI video formula from `line.txt`
next to this script into `entry.txt` under `MAKEFUN_OUTPUT_DIR` (or `/output`),
ensuring world-readable 0644 permissions regardless of working directory.
"""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return the configured output directory, defaulting to `/output`."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy `line.txt` into the output directory as a world-readable `entry.txt`."""
    # Resolve `line.txt` relative to this file so execution works from any cwd.
    source_path = Path(__file__).resolve().parent / "line.txt"

    # Resolve and ensure the target output directory exists before writing.
    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    # Write raw UTF-8 bytes verbatim and set 0644 so any runner can read it.
    output_path = output_dir / "entry.txt"
    formula_bytes = source_path.read_bytes()
    output_path.write_bytes(formula_bytes)
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
