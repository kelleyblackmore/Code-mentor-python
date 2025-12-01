#!/usr/bin/env python3
"""Script to build the Python code dataset from raw_code directory."""

import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from mentor.dataset.collect_python_files import build_dataset


def main() -> None:
    """Build dataset from raw_code directory."""
    raw_code_dir = Path("data/raw_code")
    output_dir = Path("data/datasets/python_code")

    if not raw_code_dir.exists():
        print(f"Creating directory: {raw_code_dir}")
        raw_code_dir.mkdir(parents=True, exist_ok=True)
        print(f"\nPlease add Python projects to {raw_code_dir}/")
        print("Then run this script again.")
        return

    print(f"Building dataset from: {raw_code_dir}")
    ds = build_dataset(root_dir=str(raw_code_dir), save_path=str(output_dir))

    print(f"\n✓ Dataset created with {len(ds)} files")
    print(f"  Saved to: {output_dir}")

    if len(ds) > 0:
        print(f"\nExample entry:")
        print(f"  Path: {ds[0]['path']}")
        print(f"  Length: {len(ds[0]['text'])} characters")


if __name__ == "__main__":
    main()
