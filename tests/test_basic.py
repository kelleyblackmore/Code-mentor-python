"""Simple tests for the Python Code Mentor."""

from pathlib import Path

from mentor.agent.tools import run_ruff, run_mypy
from mentor.dataset.rules_pairs_builder import seed_rules_examples


def test_rules_examples() -> None:
    """Test that seed rules examples are valid."""
    examples = seed_rules_examples()
    assert len(examples) > 0
    assert all("problem" in ex for ex in examples)
    assert all("bad_code" in ex for ex in examples)
    assert all("fixed_code" in ex for ex in examples)


def test_tools_on_example() -> None:
    """Test that tools can run on example files."""
    bad_code_path = Path(__file__).parent.parent / "examples" / "bad_code.py"
    
    if bad_code_path.exists():
        ruff_output = run_ruff(str(bad_code_path))
        assert isinstance(ruff_output, str)
        
        mypy_output = run_mypy(str(bad_code_path))
        assert isinstance(mypy_output, str)
