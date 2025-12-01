# Contributing to Python Code Mentor

Thank you for your interest in contributing! This is a learning project that welcomes contributions of all kinds.

## How to Contribute

### 1. Reporting Issues

If you find a bug or have a suggestion:
- Check if the issue already exists
- Open a new issue with a clear title and description
- Include steps to reproduce (for bugs)
- Include your environment details (Python version, OS, etc.)

### 2. Code Contributions

#### Getting Started

1. Fork the repository
2. Clone your fork:
   ```bash
   git clone https://github.com/YOUR_USERNAME/Code-mentor-python.git
   cd Code-mentor-python
   ```

3. Install in development mode:
   ```bash
   pip install -e ".[dev]"
   ```

4. Create a new branch:
   ```bash
   git checkout -b feature/your-feature-name
   ```

#### Making Changes

1. **Code Style**: Follow PEP 8 (we use ruff and mypy)
   ```bash
   ruff check src/
   mypy src/
   ```

2. **Type Hints**: Add type hints to all functions
3. **Docstrings**: Use Google-style docstrings
4. **Tests**: Add tests for new functionality
   ```bash
   pytest tests/
   ```

#### Commit Messages

Use clear, descriptive commit messages:
```
Add support for pylint integration

- Add run_pylint function to tools.py
- Update agent loop to include pylint output
- Add tests for pylint wrapper
```

#### Pull Requests

1. Update CHANGELOG.md under "Unreleased" section
2. Ensure all tests pass
3. Update documentation if needed
4. Push to your fork and open a PR
5. Describe your changes clearly in the PR description

### 3. Documentation Contributions

Improvements to documentation are always welcome:
- Fix typos or unclear explanations
- Add examples or tutorials
- Improve architecture diagrams
- Translate documentation

### 4. Dataset Contributions

Help improve the rules dataset:
- Add more seed examples to `rules_pairs_builder.py`
- Share patterns from your own codebase
- Improve existing examples

## Development Setup

### Prerequisites
- Python 3.9+
- Git
- (Optional) GPU for model testing

### Full Setup

```bash
# Clone and install
git clone https://github.com/kelleyblackmore/Code-mentor-python.git
cd Code-mentor-python
pip install -e ".[dev]"

# Build datasets
python scripts/build_rules.py

# Run tests
pytest tests/ -v

# Verify setup
python scripts/verify_setup.py
```

## Code Review Process

1. Maintainers will review your PR
2. Address any feedback
3. Once approved, it will be merged
4. Your contribution will be included in the next release

## Areas We Need Help

### High Priority
- [ ] More seed examples for the rules dataset
- [ ] Support for additional linting tools (pylint, bandit)
- [ ] Better prompt engineering for different code patterns
- [ ] Performance optimizations for large files
- [ ] Better error messages and user feedback

### Medium Priority
- [ ] Web UI (Gradio or Streamlit)
- [ ] Pre-commit hook integration
- [ ] VS Code extension
- [ ] Support for project-wide analysis
- [ ] Batch processing mode

### Nice to Have
- [ ] Support for other languages (JavaScript, TypeScript, etc.)
- [ ] Cloud deployment examples (AWS, GCP, Azure)
- [ ] Docker support
- [ ] CI/CD pipeline examples
- [ ] Telemetry and analytics

## Testing Guidelines

### Unit Tests
Test individual functions in isolation:
```python
def test_run_ruff():
    output = run_ruff("examples/bad_code.py")
    assert isinstance(output, str)
    assert len(output) > 0
```

### Integration Tests
Test complete workflows:
```python
def test_review_file_workflow():
    result = review_file("examples/bad_code.py", run_tools=False)
    assert result is not None
```

### Manual Testing
Before submitting:
1. Test CLI on real files
2. Verify error handling
3. Check memory usage
4. Test with different models (if possible)

## Style Guide

### Python Code
- Follow PEP 8
- Use type hints everywhere
- Max line length: 100 characters
- Use descriptive variable names
- Add docstrings to all public functions

### Documentation
- Use Markdown for all docs
- Include code examples
- Keep explanations clear and concise
- Use proper heading hierarchy

### Commit Messages
- Use present tense ("Add feature" not "Added feature")
- Keep first line under 50 characters
- Add detailed description if needed
- Reference issues: "Fixes #123"

## Questions?

- Open a Discussion on GitHub
- Check existing Issues
- Review the documentation

## Code of Conduct

Be respectful, inclusive, and constructive. This is a learning project—we're all here to improve!

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

Thank you for contributing to Python Code Mentor! 🎉
