#!/usr/bin/env python3
"""Script to build the rules pairs dataset."""

import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from mentor.dataset.rules_pairs_builder import build_rules_dataset


def main() -> None:
    """Build the rules pairs dataset."""
    output_dir = Path("data/datasets/rules_pairs_seed")
    output_dir.parent.mkdir(parents=True, exist_ok=True)

    print("Building rules pairs dataset...")
    ds = build_rules_dataset(save_path=str(output_dir))

    print(f"\n✓ Rules dataset created with {len(ds)} examples")
    print(f"  Saved to: {output_dir}")

    print("\nExample entries:")
    for i in range(min(2, len(ds))):
        print(f"\n--- Example {i+1} ---")
        print(f"Problem: {ds[i]['problem']}")
        print(f"Bad code:\n{ds[i]['bad_code']}")
        print(f"Fixed code:\n{ds[i]['fixed_code']}")


if __name__ == "__main__":
    main()
