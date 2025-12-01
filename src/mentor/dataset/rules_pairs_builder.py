"""Build training pairs for rules-based code improvements."""

from datasets import Dataset


def seed_rules_examples() -> list[dict[str, str]]:
    """
    Create seed examples of bad code -> good code transformations.

    Returns:
        List of dictionaries with problem, bad_code, tool_output, fixed_code, explanation
    """
    examples = [
        {
            "problem": "Refactor to follow PEP 8 and add type hints.",
            "bad_code": "def add(a,b):\n return a+b\n",
            "tool_output": "",
            "fixed_code": (
                "def add(a: int, b: int) -> int:\n"
                '    """Return the sum of two integers."""\n'
                "    return a + b\n"
            ),
            "explanation": (
                "Add spaces after commas, use 4-space indent, "
                "add type hints, and a docstring."
            ),
        },
        {
            "problem": "Fix variable naming and add docstring.",
            "bad_code": "def calc(x):\n    y=x*2\n    return y\n",
            "tool_output": "E231 missing whitespace after ':'",
            "fixed_code": (
                "def calc(x: float) -> float:\n"
                '    """Calculate double the input value."""\n'
                "    result = x * 2\n"
                "    return result\n"
            ),
            "explanation": "Use descriptive variable names, add type hints, and docstring.",
        },
        {
            "problem": "Improve exception handling and add type hints.",
            "bad_code": (
                "def divide(a, b):\n" "    try:\n" "        return a/b\n" "    except:\n" "        return None\n"
            ),
            "tool_output": "",
            "fixed_code": (
                "def divide(a: float, b: float) -> float | None:\n"
                '    """Divide two numbers safely."""\n'
                "    try:\n"
                "        return a / b\n"
                "    except ZeroDivisionError:\n"
                "        return None\n"
            ),
            "explanation": "Add type hints, specify exception type, add docstring.",
        },
        {
            "problem": "Convert to list comprehension and add type hints.",
            "bad_code": (
                "def get_evens(numbers):\n"
                "    result = []\n"
                "    for n in numbers:\n"
                "        if n % 2 == 0:\n"
                "            result.append(n)\n"
                "    return result\n"
            ),
            "tool_output": "",
            "fixed_code": (
                "def get_evens(numbers: list[int]) -> list[int]:\n"
                '    """Return only even numbers from the input list."""\n'
                "    return [n for n in numbers if n % 2 == 0]\n"
            ),
            "explanation": "Use list comprehension, add type hints and docstring.",
        },
        {
            "problem": "Use f-strings instead of string concatenation.",
            "bad_code": (
                "def greet(name):\n" "    return 'Hello, ' + name + '!'\n"
            ),
            "tool_output": "",
            "fixed_code": (
                "def greet(name: str) -> str:\n"
                '    """Return a greeting message."""\n'
                "    return f'Hello, {name}!'\n"
            ),
            "explanation": "Use f-strings for string formatting, add type hints.",
        },
    ]

    return examples


def build_rules_dataset(save_path: str | None = None) -> Dataset:
    """
    Build a dataset of code improvement rules.

    Args:
        save_path: Optional path to save the dataset

    Returns:
        HuggingFace Dataset object
    """
    data = seed_rules_examples()
    ds = Dataset.from_list(data)

    if save_path:
        print(f"Saving rules dataset to: {save_path}")
        ds.save_to_disk(save_path)

    return ds


if __name__ == "__main__":
    ds = build_rules_dataset(save_path="data/datasets/rules_pairs_seed")
    print(f"Created rules dataset with {len(ds)} examples")
    print("\nFirst example:")
    print(f"Problem: {ds[0]['problem']}")
    print(f"Bad code:\n{ds[0]['bad_code']}")
    print(f"Fixed code:\n{ds[0]['fixed_code']}")
