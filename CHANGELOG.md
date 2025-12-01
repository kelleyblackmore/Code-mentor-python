# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2025-11-30

### Added
- Initial release of Python Code Mentor
- CLI tool (`python-code-mentor`) for code review and improvement
- Integration with ruff, mypy, and pytest for static analysis
- Support for loading base LLMs (StarCoder, CodeLlama, etc.)
- LoRA fine-tuning capabilities with PEFT
- Dataset collection utilities for building custom training data
- Seed rules dataset with 5 code improvement examples
- Comprehensive documentation (README, Quick Start, Architecture guide)
- Example files demonstrating bad vs good code
- Basic test suite with pytest
- Helper scripts for building datasets and fine-tuning

### Features
- **AI-Powered Review**: Uses code-specialized LLMs to suggest improvements
- **Tool Integration**: Runs ruff and mypy before making suggestions
- **Best Practices**: Enforces PEP 8, type hints, and Pythonic patterns
- **Customizable**: Fine-tune on your own codebase
- **Multiple Modes**: Review-only, auto-fix with `--write`, skip tools with `--no-tools`
- **Model Flexibility**: Support for any HuggingFace causal LM
- **Adapter Support**: Load LoRA adapters with `--adapter` flag

### Documentation
- Complete README with installation and usage instructions
- Quick Start guide for getting up and running
- Architecture overview with system flow diagrams
- Project summary documenting all phases
- Inline code documentation and type hints

### Technical Details
- Python 3.9+ support
- PyTorch-based inference
- HuggingFace Transformers integration
- PEFT/LoRA for efficient fine-tuning
- Subprocess-based tool execution with timeouts
- Clean package structure with separation of concerns

[0.1.0]: https://github.com/kelleyblackmore/Code-mentor-python/releases/tag/v0.1.0
