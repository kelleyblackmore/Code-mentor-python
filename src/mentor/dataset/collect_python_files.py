"""Collect Python files from local repositories and build datasets."""

import os
from typing import Any

from datasets import Dataset


def collect_python_files(root_dir: str) -> list[dict[str, str]]:
    """
    Recursively collect all Python files from a directory.

    Args:
        root_dir: Root directory to search for Python files

    Returns:
        List of dictionaries with 'path' and 'text' keys
    """
    samples = []

    for dirpath, _, filenames in os.walk(root_dir):
        for fname in filenames:
            if fname.endswith(".py"):
                path = os.path.join(dirpath, fname)
                try:
                    with open(path, "r", encoding="utf-8") as f:
                        code = f.read()
                except UnicodeDecodeError:
                    print(f"Skipping file with encoding issues: {path}")
                    continue
                except Exception as e:
                    print(f"Error reading {path}: {e}")
                    continue

                if code.strip():
                    samples.append({"path": path, "text": code})

    return samples


def build_dataset(root_dir: str, save_path: str | None = None) -> Dataset:
    """
    Build a HuggingFace dataset from Python files in a directory.

    Args:
        root_dir: Root directory containing Python code
        save_path: Optional path to save the dataset

    Returns:
        HuggingFace Dataset object
    """
    print(f"Collecting Python files from: {root_dir}")
    data = collect_python_files(root_dir)
    print(f"Found {len(data)} Python files")

    ds = Dataset.from_list(data)

    if save_path:
        print(f"Saving dataset to: {save_path}")
        ds.save_to_disk(save_path)

    return ds


if __name__ == "__main__":
    # Example usage: collect from data/raw_code directory
    import sys

    if len(sys.argv) > 1:
        root = sys.argv[1]
    else:
        root = "data/raw_code"

    output_path = "data/datasets/python_code"

    ds = build_dataset(root_dir=root, save_path=output_path)
    print(f"\nDataset created with {len(ds)} examples")
    if len(ds) > 0:
        print(f"Example: {ds[0]['path']}")
