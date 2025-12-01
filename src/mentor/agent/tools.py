"""Tool wrappers for static analysis and testing."""

import subprocess
from pathlib import Path


def run_ruff(path: str) -> str:
    """
    Run ruff linter on a Python file.

    Args:
        path: Path to Python file

    Returns:
        Combined stdout and stderr from ruff
    """
    try:
        result = subprocess.run(
            ["ruff", "check", path],
            text=True,
            capture_output=True,
            timeout=30,
        )
        output = result.stdout + result.stderr
        return output.strip() if output.strip() else "No issues found."
    except FileNotFoundError:
        return "Error: ruff not installed. Run: pip install ruff"
    except subprocess.TimeoutExpired:
        return "Error: ruff timed out"
    except Exception as e:
        return f"Error running ruff: {e}"


def run_mypy(path: str) -> str:
    """
    Run mypy type checker on a Python file.

    Args:
        path: Path to Python file

    Returns:
        Combined stdout and stderr from mypy
    """
    try:
        result = subprocess.run(
            ["mypy", path, "--ignore-missing-imports"],
            text=True,
            capture_output=True,
            timeout=30,
        )
        output = result.stdout + result.stderr
        return output.strip() if output.strip() else "No issues found."
    except FileNotFoundError:
        return "Error: mypy not installed. Run: pip install mypy"
    except subprocess.TimeoutExpired:
        return "Error: mypy timed out"
    except Exception as e:
        return f"Error running mypy: {e}"


def run_pytest(path: str) -> str:
    """
    Run pytest on a file or directory.

    Args:
        path: Path to test file or directory

    Returns:
        Combined stdout and stderr from pytest
    """
    try:
        p = Path(path)
        result = subprocess.run(
            ["pytest", "-q", str(p.name)],
            cwd=str(p.parent) if p.is_file() else str(p),
            text=True,
            capture_output=True,
            timeout=60,
        )
        output = result.stdout + result.stderr
        return output.strip() if output.strip() else "No tests found."
    except FileNotFoundError:
        return "Error: pytest not installed. Run: pip install pytest"
    except subprocess.TimeoutExpired:
        return "Error: pytest timed out"
    except Exception as e:
        return f"Error running pytest: {e}"


def run_black(path: str, check_only: bool = True) -> str:
    """
    Run black formatter to check or format code.

    Args:
        path: Path to Python file
        check_only: If True, only check formatting; if False, apply changes

    Returns:
        Output from black
    """
    try:
        cmd = ["black", path]
        if check_only:
            cmd.append("--check")

        result = subprocess.run(
            cmd,
            text=True,
            capture_output=True,
            timeout=30,
        )
        output = result.stdout + result.stderr
        return output.strip() if output.strip() else "Code is properly formatted."
    except FileNotFoundError:
        return "Error: black not installed. Run: pip install black"
    except subprocess.TimeoutExpired:
        return "Error: black timed out"
    except Exception as e:
        return f"Error running black: {e}"


if __name__ == "__main__":
    # Test the tools
    import sys

    if len(sys.argv) > 1:
        test_file = sys.argv[1]
        print(f"Testing tools on: {test_file}\n")
        print("=== Ruff ===")
        print(run_ruff(test_file))
        print("\n=== Mypy ===")
        print(run_mypy(test_file))
    else:
        print("Usage: python tools.py <path_to_python_file>")
