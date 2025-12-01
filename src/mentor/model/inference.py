"""Generate code improvements using the loaded model."""

from typing import Any

import torch
from transformers import PreTrainedModel, PreTrainedTokenizer


def generate_revision(
    model: PreTrainedModel,
    tokenizer: PreTrainedTokenizer,
    prompt: str,
    max_new_tokens: int = 512,
    temperature: float = 0.5,
    top_p: float = 0.9,
) -> str:
    """
    Generate improved code using the model.

    Args:
        model: The language model
        tokenizer: The tokenizer
        prompt: Input prompt with code and instructions
        max_new_tokens: Maximum tokens to generate
        temperature: Sampling temperature
        top_p: Nucleus sampling parameter

    Returns:
        Generated text (improved code)
    """
    inputs = tokenizer(prompt, return_tensors="pt").to(model.device)

    with torch.no_grad():
        outputs = model.generate(
            **inputs,
            max_new_tokens=max_new_tokens,
            do_sample=True,
            top_p=top_p,
            temperature=temperature,
            pad_token_id=tokenizer.pad_token_id,
            eos_token_id=tokenizer.eos_token_id,
        )

    generated_text = tokenizer.decode(outputs[0], skip_special_tokens=True)

    # Try to extract just the generated portion (after the prompt)
    # This is a naive approach; adjust based on your model's behavior
    if len(generated_text) > len(prompt):
        generated_text = generated_text[len(prompt):]

    # Try to extract code from markdown fences if present
    if "```python" in generated_text:
        parts = generated_text.split("```python")
        if len(parts) > 1:
            code_part = parts[-1]
            if "```" in code_part:
                code_part = code_part.split("```")[0]
            generated_text = code_part

    return generated_text.strip()
