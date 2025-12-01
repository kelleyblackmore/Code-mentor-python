# Quick Start Guide

This guide will walk you through setting up and using Python Code Mentor.

## Step 1: Installation

```bash
# Make sure you're in the project directory
cd /workspaces/Code-mentor-python

# Install the package in development mode
pip install -e .
```

## Step 2: Try It Out (Without Model Loading)

First, let's test the tools independently:

```bash
# Test ruff on the example file
ruff check examples/bad_code.py

# Test mypy on the example file
mypy examples/bad_code.py
```

## Step 3: Build the Rules Dataset

Create the seed dataset of code improvements:

```bash
python scripts/build_rules.py
```

This creates a small dataset with examples of code transformations.

## Step 4: Try the Full Pipeline (Requires GPU/Model)

⚠️ **Note**: This step requires significant compute resources (GPU recommended) and will download a ~3GB model.

```bash
# Review a file (prints improved code)
python-code-mentor examples/bad_code.py

# Write improvements back to file
python-code-mentor examples/bad_code.py --write
```

## Step 5: Build Your Own Dataset (Optional)

To train on your own code:

```bash
# Create the data directory
mkdir -p data/raw_code

# Copy or symlink your Python projects
cp -r ~/my-project data/raw_code/my-project

# Build the dataset
python scripts/build_dataset.py
```

## Step 6: Fine-Tune (Optional, Advanced)

Fine-tune the model on your coding style:

```bash
python scripts/finetune.py \
    --model bigcode/starcoder2-3b \
    --dataset data/datasets/rules_pairs_seed \
    --output checkpoints/my-mentor \
    --epochs 3
```

Then use your fine-tuned model:

```bash
python-code-mentor examples/bad_code.py --adapter checkpoints/my-mentor
```

## Alternative: Use Smaller/CPU Models

If you don't have a GPU, consider using smaller models:

```bash
# Use a smaller model (still requires significant RAM)
python-code-mentor examples/bad_code.py --model "bigcode/tiny_starcoder_py"
```

## Testing Without Models

You can test the infrastructure without loading models:

```bash
# Run basic tests
pytest tests/

# Test tool wrappers directly
python src/mentor/agent/tools.py examples/bad_code.py

# Build and inspect datasets
python -m mentor.dataset.rules_pairs_builder
```

## Common Issues

### Out of Memory
If you get OOM errors, try:
- Using a smaller model
- Reducing batch size in fine-tuning
- Using CPU instead of GPU (slower)

### Missing Dependencies
If imports fail:
```bash
pip install -e . --force-reinstall
```

### Model Download Fails
Models are downloaded from HuggingFace. Ensure you have:
- Internet connection
- Sufficient disk space (~5GB per model)
- HuggingFace token (for gated models)

## Next Steps

1. **Experiment**: Try the tool on your own Python files
2. **Customize**: Edit prompts in `src/mentor/agent/loop.py`
3. **Extend**: Add more examples to `src/mentor/dataset/rules_pairs_builder.py`
4. **Share**: Contribute improvements back to the project!

## Tips

- Start with small files to test
- Review AI suggestions carefully before applying
- Use `--no-tools` for faster (but less informed) suggestions
- Keep a backup of files before using `--write`
