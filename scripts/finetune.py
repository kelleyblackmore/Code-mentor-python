#!/usr/bin/env python3
"""Script to fine-tune the model on custom datasets."""

import argparse
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from mentor.model.finetune import finetune_model


def main() -> None:
    """Fine-tune a model on the rules dataset."""
    parser = argparse.ArgumentParser(
        description="Fine-tune a code model on your datasets"
    )
    parser.add_argument(
        "--model",
        default="bigcode/starcoder2-3b",
        help="Base model name",
    )
    parser.add_argument(
        "--dataset",
        default="data/datasets/rules_pairs_seed",
        help="Path to training dataset",
    )
    parser.add_argument(
        "--output",
        default="checkpoints/code-mentor-lora",
        help="Output directory for model checkpoints",
    )
    parser.add_argument(
        "--epochs",
        type=int,
        default=3,
        help="Number of training epochs",
    )
    parser.add_argument(
        "--batch-size",
        type=int,
        default=4,
        help="Training batch size",
    )
    parser.add_argument(
        "--learning-rate",
        type=float,
        default=2e-4,
        help="Learning rate",
    )

    args = parser.parse_args()

    # Check dataset exists
    dataset_path = Path(args.dataset)
    if not dataset_path.exists():
        print(f"Error: Dataset not found at {args.dataset}")
        print("\nRun this first:")
        print("  python scripts/build_rules.py")
        sys.exit(1)

    print("=" * 60)
    print("Fine-Tuning Configuration")
    print("=" * 60)
    print(f"Model: {args.model}")
    print(f"Dataset: {args.dataset}")
    print(f"Output: {args.output}")
    print(f"Epochs: {args.epochs}")
    print(f"Batch size: {args.batch_size}")
    print(f"Learning rate: {args.learning_rate}")
    print("=" * 60)

    try:
        finetune_model(
            model_name=args.model,
            dataset_path=args.dataset,
            output_dir=args.output,
            num_epochs=args.epochs,
            batch_size=args.batch_size,
            learning_rate=args.learning_rate,
        )

        print("\n" + "=" * 60)
        print("✓ Fine-tuning complete!")
        print("=" * 60)
        print(f"\nUse your fine-tuned model:")
        print(f"  python-code-mentor myfile.py --adapter {args.output}")

    except KeyboardInterrupt:
        print("\n\nTraining interrupted by user")
        sys.exit(130)
    except Exception as e:
        print(f"\n\nError during training: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
