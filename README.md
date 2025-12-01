# Python Code Mentor 🐍✨

An AI-powered Python code review and improvement tool that combines large language models with static analysis tools to help you write better Python code.

## Features

- **AI-Powered Review**: Uses code-specialized LLMs (like StarCoder) to understand and improve your code
- **Tool Integration**: Runs `ruff` and `mypy` to catch issues before suggesting improvements
- **Best Practices**: Enforces PEP 8, type hints, docstrings, and Pythonic patterns
- **Customizable**: Fine-tune on your own codebase to learn your team's style
- **Easy to Use**: Simple CLI interface

## Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/python-code-mentor.git
cd python-code-mentor

# Install in development mode
pip install -e .

# Or install with dev dependencies
pip install -e ".[dev]"
```

## Quick Start

```bash
# Review a Python file
python-code-mentor path/to/your_file.py

# Write improvements directly to the file
python-code-mentor path/to/your_file.py --write

# Use a different model
python-code-mentor your_file.py --model "WizardLM/WizardCoder-Python-7B-V1.0"

# Skip tool integration (faster but less accurate)
python-code-mentor your_file.py --no-tools
```

## Project Structure

```
python-code-mentor/
├── src/mentor/
│   ├── cli/              # Command-line interface
│   ├── agent/            # Review loop and tools
│   ├── model/            # Model loading and fine-tuning
│   ├── dataset/          # Dataset building utilities
│   └── config.py         # Configuration
├── data/
│   ├── raw_code/         # Your Python repos (not committed)
│   └── datasets/         # Processed datasets
├── scripts/              # Helper scripts
└── pyproject.toml
```

## Workflow

### Phase 1: Use Base Model

Start with a pre-trained code model:

```bash
python-code-mentor my_script.py
```

### Phase 2: Build Your Dataset

Collect Python code from your projects:

```bash
# Copy/symlink your Python projects into data/raw_code/
ln -s ~/projects/my-python-app data/raw_code/my-python-app

# Build the dataset
python scripts/build_dataset.py
```

### Phase 3: Create Rules Dataset

Build examples of code improvements:

```bash
# Generate seed rules dataset
python scripts/build_rules.py
```

This creates a dataset with 5+ examples of bad → good code transformations.

### Phase 4: Fine-Tune (Optional)

Train the model on your coding style:

```bash
python scripts/finetune.py \
    --model bigcode/starcoder2-3b \
    --dataset data/datasets/rules_pairs_seed \
    --output checkpoints/my-mentor
```

Then use your fine-tuned model:

```bash
python-code-mentor my_script.py --adapter checkpoints/my-mentor
```

## How It Works

1. **Read Code**: Load the Python file you want to review
2. **Run Tools**: Execute `ruff` (linting) and `mypy` (type checking)
3. **Build Prompt**: Create a prompt with the code + tool outputs
4. **Generate**: Ask the LLM to provide improved code
5. **Output**: Display or write the improved version

## Configuration

Edit `src/mentor/config.py` to customize:

- Default model
- Token limits
- Temperature and sampling params
- Which tools to run

## Examples

### Before

```python
def calc(x,y):
    return x+y
```

### After

```python
def calc(x: float, y: float) -> float:
    """Calculate the sum of two numbers."""
    return x + y
```

## Development

```bash
# Install dev dependencies
pip install -e ".[dev]"

# Run the CLI
python-code-mentor examples/bad_code.py

# Make scripts executable
chmod +x scripts/*.py
```

## Roadmap

- [ ] Support for entire project analysis (not just single files)
- [ ] Web UI for easier interaction
- [ ] Integration with pre-commit hooks
- [ ] Support for more languages (JavaScript, TypeScript, etc.)
- [ ] Team style guides as configs
- [ ] Explain mode (why each change was made)

## Contributing

Contributions welcome! This is a learning project, so feel free to:

- Add more seed examples to the rules dataset
- Improve prompt engineering
- Add support for more tools (black, pylint, etc.)
- Create better fine-tuning recipes

## License

MIT License

## Acknowledgments

- Built with [HuggingFace Transformers](https://huggingface.co/transformers/)
- Uses [Ruff](https://github.com/astral-sh/ruff) for linting
- Powered by models like [StarCoder](https://huggingface.co/bigcode/starcoder2-3b)

---

**Note**: This tool uses AI models that may not always be correct. Always review suggested changes before applying them to production code!