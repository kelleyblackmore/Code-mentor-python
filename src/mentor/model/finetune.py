"""Fine-tune models on custom datasets using LoRA."""

from pathlib import Path
from typing import Any

import torch
from datasets import Dataset, load_from_disk
from peft import LoraConfig, get_peft_model
from transformers import (
    AutoModelForCausalLM,
    AutoTokenizer,
    DataCollatorForLanguageModeling,
    Trainer,
    TrainingArguments,
)


def prepare_training_data(
    dataset: Dataset,
    tokenizer: Any,
    max_length: int = 512,
) -> Dataset:
    """
    Prepare dataset for instruction fine-tuning.

    Args:
        dataset: Dataset with problem, bad_code, fixed_code fields
        tokenizer: Model tokenizer
        max_length: Maximum sequence length

    Returns:
        Tokenized dataset
    """

    def format_example(example: dict[str, str]) -> str:
        """Format a single example as an instruction prompt."""
        prompt = (
            "You are a senior Python engineer reviewing code.\n\n"
            f"Problem: {example['problem']}\n\n"
            "Original code:\n"
            f"```python\n{example['bad_code']}```\n\n"
        )

        if example.get("tool_output"):
            prompt += f"Tool output:\n{example['tool_output']}\n\n"

        prompt += (
            "Provide the improved code:\n"
            f"```python\n{example['fixed_code']}```\n\n"
            f"Explanation: {example['explanation']}"
        )

        return prompt

    def tokenize_function(examples: dict[str, list[Any]]) -> dict[str, Any]:
        """Tokenize examples."""
        texts = [format_example({"problem": p, "bad_code": b, "tool_output": t, 
                                 "fixed_code": f, "explanation": e})
                for p, b, t, f, e in zip(
                    examples["problem"],
                    examples["bad_code"],
                    examples["tool_output"],
                    examples["fixed_code"],
                    examples["explanation"],
                )]
        return tokenizer(texts, truncation=True, max_length=max_length)

    tokenized = dataset.map(tokenize_function, batched=True, remove_columns=dataset.column_names)
    return tokenized


def finetune_model(
    model_name: str,
    dataset_path: str,
    output_dir: str = "checkpoints/code-mentor-lora",
    num_epochs: int = 3,
    batch_size: int = 4,
    learning_rate: float = 2e-4,
    lora_r: int = 8,
    lora_alpha: int = 16,
) -> None:
    """
    Fine-tune a model using LoRA on a code improvement dataset.

    Args:
        model_name: Base model name
        dataset_path: Path to saved dataset
        output_dir: Output directory for checkpoints
        num_epochs: Number of training epochs
        batch_size: Training batch size
        learning_rate: Learning rate
        lora_r: LoRA rank
        lora_alpha: LoRA alpha parameter
    """
    print(f"Loading model: {model_name}")
    model = AutoModelForCausalLM.from_pretrained(
        model_name,
        torch_dtype=torch.float16,
        device_map="auto",
        trust_remote_code=True,
    )

    tokenizer = AutoTokenizer.from_pretrained(model_name, use_fast=True)
    if tokenizer.pad_token is None:
        tokenizer.pad_token = tokenizer.eos_token

    print(f"Loading dataset: {dataset_path}")
    dataset = load_from_disk(dataset_path)

    print("Preparing training data...")
    train_dataset = prepare_training_data(dataset, tokenizer)

    # Configure LoRA
    lora_config = LoraConfig(
        r=lora_r,
        lora_alpha=lora_alpha,
        target_modules=["q_proj", "k_proj", "v_proj", "o_proj"],
        lora_dropout=0.05,
        bias="none",
        task_type="CAUSAL_LM",
    )

    print("Applying LoRA...")
    model = get_peft_model(model, lora_config)
    model.print_trainable_parameters()

    # Training arguments
    training_args = TrainingArguments(
        output_dir=output_dir,
        num_train_epochs=num_epochs,
        per_device_train_batch_size=batch_size,
        gradient_accumulation_steps=4,
        learning_rate=learning_rate,
        fp16=True,
        logging_steps=10,
        save_steps=100,
        save_total_limit=2,
        report_to=[],
    )

    # Data collator
    data_collator = DataCollatorForLanguageModeling(tokenizer=tokenizer, mlm=False)

    # Trainer
    trainer = Trainer(
        model=model,
        args=training_args,
        train_dataset=train_dataset,
        data_collator=data_collator,
    )

    print("Starting training...")
    trainer.train()

    print(f"Saving model to: {output_dir}")
    trainer.save_model(output_dir)
    tokenizer.save_pretrained(output_dir)

    print("✓ Fine-tuning complete!")


if __name__ == "__main__":
    # Example usage
    finetune_model(
        model_name="bigcode/starcoder2-3b",
        dataset_path="data/datasets/rules_pairs_seed",
        output_dir="checkpoints/code-mentor-lora",
        num_epochs=3,
    )
