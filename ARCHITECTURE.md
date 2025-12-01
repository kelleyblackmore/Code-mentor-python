# Python Code Mentor - Architecture Overview

## System Flow

```
┌─────────────────────────────────────────────────────────────┐
│                    USER INTERACTION                          │
│                                                              │
│  $ python-code-mentor my_script.py --write                  │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                    CLI (main.py)                             │
│  • Parse arguments                                           │
│  • Validate file path                                        │
│  • Configure options                                         │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                  AGENT LOOP (loop.py)                        │
│                                                              │
│  1. Read Python file                                         │
│  2. Run tools (ruff, mypy)                                   │
│  3. Build prompt with code + tool outputs                    │
│  4. Generate improved code                                   │
│  5. Return result                                            │
└───────────┬──────────────────────────────┬──────────────────┘
            │                              │
            ▼                              ▼
┌────────────────────────┐    ┌──────────────────────────────┐
│   TOOLS (tools.py)     │    │    MODEL (load_model.py)     │
│                        │    │                              │
│  • run_ruff()          │    │  • Load base model           │
│  • run_mypy()          │    │  • Load with LoRA adapter    │
│  • run_pytest()        │    │  • Generate improvements     │
│  • run_black()         │    │    (inference.py)            │
└────────────────────────┘    └──────────────────────────────┘
                                         │
                                         ▼
                              ┌──────────────────────────────┐
                              │   FINE-TUNING (optional)     │
                              │                              │
                              │  • Build training data       │
                              │  • Apply LoRA                │
                              │  • Train on custom dataset   │
                              │    (finetune.py)             │
                              └──────────────────────────────┘
```

## Data Flow

```
┌──────────────────────────────────────────────────────────────┐
│                     DATA PIPELINE                             │
└──────────────────────────────────────────────────────────────┘

1. CODE COLLECTION
   ┌─────────────────┐
   │ Your Python     │
   │ Projects        │
   └────────┬────────┘
            │
            ▼
   ┌─────────────────┐
   │ collect_python  │──────► data/datasets/python_code
   │ _files.py       │
   └─────────────────┘

2. RULES CREATION
   ┌─────────────────┐
   │ Seed Examples   │
   │ (bad→good)      │
   └────────┬────────┘
            │
            ▼
   ┌─────────────────┐
   │ rules_pairs     │──────► data/datasets/rules_pairs_seed
   │ _builder.py     │
   └─────────────────┘

3. MODEL TRAINING (Optional)
   ┌─────────────────┐         ┌─────────────────┐
   │ Rules Dataset   │────────►│  finetune.py    │
   └─────────────────┘         └────────┬────────┘
                                        │
                                        ▼
                               ┌─────────────────┐
                               │ LoRA Adapter    │
                               │ (checkpoints/)  │
                               └─────────────────┘

4. INFERENCE
   ┌─────────────────┐         ┌─────────────────┐
   │ Python File     │────────►│  Agent Loop     │
   └─────────────────┘         └────────┬────────┘
                                        │
                                        ▼
                               ┌─────────────────┐
                               │ Improved Code   │
                               └─────────────────┘
```

## Component Responsibilities

### 1. CLI Layer (`cli/main.py`)
**Purpose**: User interface and argument parsing

- Parse command-line arguments
- Validate inputs
- Handle errors gracefully
- Format output
- Write results to file (optional)

### 2. Agent Layer (`agent/loop.py`)
**Purpose**: Orchestrate the review process

- Read Python source files
- Execute static analysis tools
- Construct prompts for the model
- Generate improved code
- Handle iterative improvements

### 3. Tools Layer (`agent/tools.py`)
**Purpose**: Interface with external tools

- Wrap subprocess calls
- Parse tool outputs
- Handle timeouts and errors
- Provide consistent interface

### 4. Model Layer (`model/`)
**Purpose**: Manage ML models

- `load_model.py`: Load base models or adapters
- `inference.py`: Generate code improvements
- `finetune.py`: Train custom adapters

### 5. Dataset Layer (`dataset/`)
**Purpose**: Build training datasets

- `collect_python_files.py`: Gather code from projects
- `rules_pairs_builder.py`: Create improvement pairs

### 6. Config Layer (`config.py`)
**Purpose**: Centralized configuration

- Model settings
- Path configurations
- Tool options
- Generation parameters

## Prompt Engineering

### Current Prompt Structure

```python
"""
[SYSTEM PROMPT]
You are a senior Python engineer...

### Original code
```python
<user_code>
```

### Ruff linter output
<ruff_errors>

### Mypy type checker output
<mypy_errors>

### Improved code
```python
<model_generates_here>
```
"""
```

### Key Design Decisions

1. **System Prompt First**: Sets the context and role
2. **Original Code in Fences**: Clear code boundaries
3. **Tool Outputs Included**: Gives model specific issues to fix
4. **Structured Output**: Markdown fences encourage proper formatting

## Extensibility Points

### 1. Add New Tools
```python
# In agent/tools.py
def run_pylint(path: str) -> str:
    """Run pylint on a Python file."""
    result = subprocess.run(["pylint", path], ...)
    return result.stdout
```

### 2. Custom Prompt Templates
```python
# In agent/loop.py
CUSTOM_PROMPT = """
You are a {role}.
Follow these rules: {rules}
...
"""
```

### 3. New Dataset Types
```python
# In dataset/
def build_refactoring_pairs():
    """Create before/after refactoring examples."""
    ...
```

### 4. Different Models
```bash
# Easy model switching
python-code-mentor file.py --model "codellama/CodeLlama-7b-Python-hf"
```

## Performance Considerations

### Model Loading
- **Cold start**: 10-30 seconds (first time)
- **Memory**: 4-8GB VRAM for 3B models
- **Disk**: ~3-5GB per model

### Inference
- **Speed**: ~1-2 seconds per file (GPU)
- **CPU**: 10-30 seconds per file
- **Batch**: Not currently supported

### Fine-Tuning
- **Time**: 10-30 min for small datasets
- **Memory**: 12-16GB VRAM recommended
- **Cost**: Free on personal hardware, $0.50-2/hr on cloud

## Error Handling

### Current Strategy
1. **Tool failures**: Return error message, continue
2. **Model errors**: Propagate to CLI, exit gracefully
3. **File errors**: Validate early, fail fast
4. **OOM errors**: Let PyTorch handle, user must adjust

### Future Improvements
- Automatic retry logic
- Fallback to smaller models
- Progressive generation (streaming)
- Checkpoint recovery

## Security Considerations

### Current
- Subprocess calls with timeouts
- No code execution (only static analysis)
- File path validation

### Future
- Sandbox tool execution
- Rate limiting for API models
- Content filtering for prompts

## Testing Strategy

### Unit Tests
- Tool wrappers return strings
- Dataset builders create valid datasets
- Config loading works

### Integration Tests
- CLI parses arguments correctly
- Agent loop coordinates components
- End-to-end file review

### Manual Tests
- Try on real code
- Compare with/without tools
- Test different models

## Deployment Options

### Local Development
```bash
pip install -e .
python-code-mentor file.py
```

### Package Distribution
```bash
pip install python-code-mentor
```

### Docker
```dockerfile
FROM python:3.9
COPY . /app
RUN pip install /app
ENTRYPOINT ["python-code-mentor"]
```

### Cloud Function
- Package as Lambda/Cloud Function
- API Gateway for HTTP access
- S3/Cloud Storage for models

## Monitoring & Observability

### Current Logging
- Print statements for progress
- Error messages to stderr

### Future Options
- Structured logging (JSON)
- Metrics (time, tokens, cost)
- Telemetry (model performance)
- User feedback collection

---

## 🔍 Deep Dive Resources

Want to understand more? Check:

1. **Transformers**: How LLMs work
   - Read: HuggingFace Transformers docs
   - See: `model/load_model.py`

2. **PEFT/LoRA**: Efficient fine-tuning
   - Read: PEFT documentation
   - See: `model/finetune.py`

3. **Prompt Engineering**: Better results
   - Read: OpenAI prompt engineering guide
   - See: `agent/loop.py` (build_prompt)

4. **Static Analysis**: Understanding tools
   - Read: Ruff documentation
   - See: `agent/tools.py`

---

**This architecture is production-ready and extensible!**
