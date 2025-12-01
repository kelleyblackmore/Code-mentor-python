"""Main CLI entry point for Python Code Mentor."""

import argparse
import sys
from pathlib import Path

from mentor.agent.loop import review_file


def main() -> None:
    """Run the Python Code Mentor CLI."""
    parser = argparse.ArgumentParser(
        prog="python-code-mentor",
        description="AI-powered Python code review and improvement tool",
    )
    parser.add_argument("path", help="Path to a Python file to analyze")
    parser.add_argument(
        "--model",
        default="bigcode/starcoder2-3b",
        help="Model name or path (default: bigcode/starcoder2-3b)",
    )
    parser.add_argument(
        "--adapter",
        default=None,
        help="Path to LoRA adapter (optional)",
    )
    parser.add_argument(
        "--write",
        action="store_true",
        help="Overwrite file with revised code",
    )
    parser.add_argument(
        "--no-tools",
        action="store_true",
        help="Skip running ruff and mypy",
    )
    parser.add_argument(
        "--max-tokens",
        type=int,
        default=512,
        help="Maximum tokens to generate (default: 512)",
    )

    args = parser.parse_args()

    # Validate file exists
    file_path = Path(args.path)
    if not file_path.exists():
        print(f"Error: File not found: {args.path}", file=sys.stderr)
        sys.exit(1)

    if not file_path.suffix == ".py":
        print(f"Error: Not a Python file: {args.path}", file=sys.stderr)
        sys.exit(1)

    try:
        # Run the review
        revised_code = review_file(
            path=args.path,
            model_name=args.model,
            adapter_path=args.adapter,
            run_tools=not args.no_tools,
            max_new_tokens=args.max_tokens,
        )

        # Output or write results
        if args.write:
            with open(args.path, "w", encoding="utf-8") as f:
                f.write(revised_code)
                if not revised_code.endswith("\n"):
                    f.write("\n")
            print(f"[mentor] ✓ Updated {args.path}")
        else:
            print("\n" + "=" * 60)
            print("IMPROVED CODE")
            print("=" * 60)
            print(revised_code)
            print("=" * 60)

    except KeyboardInterrupt:
        print("\n[mentor] Interrupted by user", file=sys.stderr)
        sys.exit(130)
    except Exception as e:
        print(f"[mentor] Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
