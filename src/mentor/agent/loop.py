"""Agent loop for automated code review and improvement."""

from pathlib import Path

from mentor.agent.tools import run_mypy, run_ruff
from mentor.model.inference import generate_revision
from mentor.model.load_model import load_base_model, load_model_with_adapter


SYSTEM_PROMPT = """You are a senior Python engineer conducting code review.
Your task is to improve Python code to follow best practices:
- PEP 8 style guidelines
- Type hints where appropriate
- Clear docstrings
- Descriptive variable names
- Proper error handling
- Pythonic patterns (list comprehensions, f-strings, etc.)

Given the original code and tool outputs, provide only the improved code."""


def build_prompt(code: str, ruff_output: str, mypy_output: str) -> str:
    """
    Build a prompt for the model with code and tool outputs.

    Args:
        code: Original Python code
        ruff_output: Output from ruff linter
        mypy_output: Output from mypy type checker

    Returns:
        Formatted prompt string
    """
    prompt = f"{SYSTEM_PROMPT}\n\n"
    prompt += "### Original code\n"
    prompt += "```python\n"
    prompt += f"{code}\n"
    prompt += "```\n\n"

    if ruff_output and "No issues found" not in ruff_output:
        prompt += "### Ruff linter output\n"
        prompt += f"{ruff_output}\n\n"

    if mypy_output and "No issues found" not in mypy_output:
        prompt += "### Mypy type checker output\n"
        prompt += f"{mypy_output}\n\n"

    prompt += "### Improved code\n"
    prompt += "```python\n"

    return prompt


def review_file(
    path: str,
    model_name: str = "bigcode/starcoder2-3b",
    adapter_path: str | None = None,
    run_tools: bool = True,
    max_new_tokens: int = 512,
    temperature: float = 0.5,
    top_p: float = 0.9,
) -> str:
    """
    Review a Python file and generate improved code.

    Args:
        path: Path to Python file
        model_name: Model name or path
        adapter_path: Optional path to LoRA adapter
        run_tools: Whether to run ruff and mypy
        max_new_tokens: Maximum tokens to generate
        temperature: Sampling temperature
        top_p: Nucleus sampling parameter

    Returns:
        Improved code
    """
    print(f"[mentor] Reviewing: {path}")

    # Load code
    code = Path(path).read_text(encoding="utf-8")

    # Run tools
    ruff_output = ""
    mypy_output = ""

    if run_tools:
        print("[mentor] Running ruff...")
        ruff_output = run_ruff(path)

        print("[mentor] Running mypy...")
        mypy_output = run_mypy(path)

    # Load model
    if adapter_path:
        print(f"[mentor] Loading model with adapter: {adapter_path}")
        model, tokenizer = load_model_with_adapter(model_name, adapter_path)
    else:
        print(f"[mentor] Loading base model: {model_name}")
        model, tokenizer = load_base_model(model_name)

    # Build prompt
    prompt = build_prompt(code, ruff_output, mypy_output)

    # Generate improved code
    print("[mentor] Generating improved code...")
    revised = generate_revision(
        model,
        tokenizer,
        prompt,
        max_new_tokens=max_new_tokens,
        temperature=temperature,
        top_p=top_p,
    )

    return revised


def review_file_iterative(
    path: str,
    model_name: str = "bigcode/starcoder2-3b",
    adapter_path: str | None = None,
    max_iterations: int = 2,
) -> str:
    """
    Review a file iteratively until tools report no issues.

    Args:
        path: Path to Python file
        model_name: Model name or path
        adapter_path: Optional path to LoRA adapter
        max_iterations: Maximum number of improvement iterations

    Returns:
        Final improved code
    """
    print(f"[mentor] Starting iterative review (max {max_iterations} iterations)")

    current_code = Path(path).read_text(encoding="utf-8")

    for i in range(max_iterations):
        print(f"\n[mentor] Iteration {i + 1}/{max_iterations}")

        # Create temporary file with current code
        temp_path = Path(path).parent / f".temp_{Path(path).name}"
        temp_path.write_text(current_code, encoding="utf-8")

        try:
            # Review
            improved = review_file(
                str(temp_path),
                model_name=model_name,
                adapter_path=adapter_path,
                run_tools=True,
            )

            # Check if improvements were made
            if improved.strip() == current_code.strip():
                print("[mentor] No further improvements suggested")
                break

            current_code = improved

        finally:
            # Clean up temp file
            if temp_path.exists():
                temp_path.unlink()

    return current_code


if __name__ == "__main__":
    # Example usage
    import sys

    if len(sys.argv) > 1:
        test_file = sys.argv[1]
        result = review_file(test_file)
        print("\n=== Improved Code ===")
        print(result)
    else:
        print("Usage: python loop.py <path_to_python_file>")
