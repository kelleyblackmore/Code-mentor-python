#!/usr/bin/env python3
"""Verify the Python Code Mentor installation and setup."""

import sys
from pathlib import Path


def check_file(path: Path, description: str) -> bool:
    """Check if a file exists."""
    if path.exists():
        print(f"✓ {description}: {path}")
        return True
    else:
        print(f"✗ {description}: {path} (MISSING)")
        return False


def check_module(module_name: str) -> bool:
    """Check if a module can be imported."""
    try:
        __import__(module_name)
        print(f"✓ Module: {module_name}")
        return True
    except ImportError as e:
        print(f"✗ Module: {module_name} (ERROR: {e})")
        return False


def main() -> None:
    """Run verification checks."""
    print("=" * 60)
    print("Python Code Mentor - Verification")
    print("=" * 60)
    print()

    checks = []
    root = Path(__file__).parent.parent

    # Check documentation
    print("📚 Documentation:")
    checks.append(check_file(root / "README.md", "README"))
    checks.append(check_file(root / "QUICKSTART.md", "Quick Start"))
    checks.append(check_file(root / "ARCHITECTURE.md", "Architecture"))
    checks.append(check_file(root / "PROJECT_SUMMARY.md", "Summary"))
    print()

    # Check configuration
    print("⚙️  Configuration:")
    checks.append(check_file(root / "pyproject.toml", "Package Config"))
    checks.append(check_file(root / ".gitignore", "Git Ignore"))
    checks.append(check_file(root / "LICENSE", "License"))
    print()

    # Check source structure
    print("📦 Source Code:")
    checks.append(check_file(root / "src/mentor/__init__.py", "Package Init"))
    checks.append(check_file(root / "src/mentor/config.py", "Config"))
    checks.append(check_file(root / "src/mentor/cli/main.py", "CLI"))
    checks.append(check_file(root / "src/mentor/agent/loop.py", "Agent Loop"))
    checks.append(check_file(root / "src/mentor/agent/tools.py", "Tools"))
    checks.append(check_file(root / "src/mentor/model/load_model.py", "Model Loader"))
    checks.append(check_file(root / "src/mentor/model/inference.py", "Inference"))
    checks.append(check_file(root / "src/mentor/model/finetune.py", "Fine-tuning"))
    checks.append(check_file(root / "src/mentor/dataset/collect_python_files.py", "Collector"))
    checks.append(check_file(root / "src/mentor/dataset/rules_pairs_builder.py", "Rules Builder"))
    print()

    # Check scripts
    print("🔧 Scripts:")
    checks.append(check_file(root / "scripts/build_dataset.py", "Build Dataset"))
    checks.append(check_file(root / "scripts/build_rules.py", "Build Rules"))
    checks.append(check_file(root / "scripts/finetune.py", "Fine-tune"))
    print()

    # Check examples
    print("📝 Examples:")
    checks.append(check_file(root / "examples/bad_code.py", "Bad Code Example"))
    checks.append(check_file(root / "examples/good_code.py", "Good Code Example"))
    print()

    # Check tests
    print("🧪 Tests:")
    checks.append(check_file(root / "tests/test_basic.py", "Basic Tests"))
    print()

    # Check dataset
    print("📊 Data:")
    dataset_path = root / "data/datasets/rules_pairs_seed"
    if dataset_path.exists():
        print(f"✓ Rules Dataset: {dataset_path}")
        checks.append(True)
    else:
        print(f"⚠ Rules Dataset: {dataset_path} (run: python scripts/build_rules.py)")
        checks.append(False)
    print()

    # Check modules can be imported
    print("🐍 Module Imports:")
    checks.append(check_module("mentor"))
    checks.append(check_module("mentor.cli.main"))
    checks.append(check_module("mentor.agent.tools"))
    checks.append(check_module("mentor.model.load_model"))
    print()

    # Check dependencies
    print("📦 Dependencies:")
    for pkg in ["transformers", "datasets", "peft", "torch", "ruff", "mypy"]:
        checks.append(check_module(pkg))
    print()

    # Summary
    print("=" * 60)
    passed = sum(checks)
    total = len(checks)
    percentage = (passed / total) * 100

    print(f"Results: {passed}/{total} checks passed ({percentage:.1f}%)")
    print("=" * 60)
    print()

    if passed == total:
        print("🎉 SUCCESS! Everything is set up correctly.")
        print()
        print("Try it out:")
        print("  python-code-mentor examples/bad_code.py")
        print()
        sys.exit(0)
    elif percentage >= 80:
        print("⚠️  MOSTLY READY! A few optional components missing.")
        print()
        print("You can still use the tool. To complete setup:")
        print("  python scripts/build_rules.py")
        print()
        sys.exit(0)
    else:
        print("❌ SETUP INCOMPLETE. Please install dependencies:")
        print("  pip install -e .")
        print()
        sys.exit(1)


if __name__ == "__main__":
    main()
