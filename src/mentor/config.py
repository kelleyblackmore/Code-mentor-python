"""Configuration settings for the Python Code Mentor."""

from dataclasses import dataclass
from pathlib import Path


@dataclass
class MentorConfig:
    """Configuration for the mentor system."""

    # Model settings
    model_name: str = "bigcode/starcoder2-3b"
    max_new_tokens: int = 512
    temperature: float = 0.5
    top_p: float = 0.9

    # Paths
    data_dir: Path = Path("data")
    raw_code_dir: Path = Path("data/raw_code")
    datasets_dir: Path = Path("data/datasets")

    # Tool settings
    run_ruff: bool = True
    run_mypy: bool = True
    run_pytest: bool = False

    def __post_init__(self) -> None:
        """Ensure paths are Path objects."""
        self.data_dir = Path(self.data_dir)
        self.raw_code_dir = Path(self.raw_code_dir)
        self.datasets_dir = Path(self.datasets_dir)
