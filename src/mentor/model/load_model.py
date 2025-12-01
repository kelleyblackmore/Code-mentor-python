"""Load and manage language models for code review."""

from typing import Any

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer, PreTrainedModel, PreTrainedTokenizer


def load_base_model(
    model_name: str,
    torch_dtype: torch.dtype = torch.float16,
    device_map: str = "auto",
) -> tuple[PreTrainedModel, PreTrainedTokenizer]:
    """
    Load a base causal language model and tokenizer.

    Args:
        model_name: HuggingFace model name or local path
        torch_dtype: Data type for model weights
        device_map: Device mapping strategy

    Returns:
        Tuple of (model, tokenizer)
    """
    print(f"Loading model: {model_name}")

    tokenizer = AutoTokenizer.from_pretrained(model_name, use_fast=True)
    if tokenizer.pad_token is None:
        tokenizer.pad_token = tokenizer.eos_token

    model = AutoModelForCausalLM.from_pretrained(
        model_name,
        torch_dtype=torch_dtype,
        device_map=device_map,
        trust_remote_code=True,
    )

    print(f"Model loaded on: {model.device}")
    return model, tokenizer


def load_model_with_adapter(
    base_model_name: str,
    adapter_path: str,
    torch_dtype: torch.dtype = torch.float16,
) -> tuple[PreTrainedModel, PreTrainedTokenizer]:
    """
    Load a model with a LoRA adapter.

    Args:
        base_model_name: Base model name
        adapter_path: Path to LoRA adapter
        torch_dtype: Data type for model weights

    Returns:
        Tuple of (model, tokenizer)
    """
    from peft import PeftModel

    print(f"Loading base model: {base_model_name}")
    model, tokenizer = load_base_model(base_model_name, torch_dtype=torch_dtype)

    print(f"Loading adapter from: {adapter_path}")
    model = PeftModel.from_pretrained(model, adapter_path)
    model = model.merge_and_unload()

    return model, tokenizer


if __name__ == "__main__":
    # Test model loading
    model, tokenizer = load_base_model("bigcode/starcoder2-3b")
    print(f"✓ Model loaded successfully")
    print(f"  Vocab size: {len(tokenizer)}")
    print(f"  Model type: {type(model).__name__}")
