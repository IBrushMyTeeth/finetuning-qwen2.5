"""
Model evaluation and inference utilities.

This module provides utilities for tokenizing user prompts and evaluating
a model's generated solutions against expected solutions from a dataset.

Two prompt formatting strategies are supported:
    - prompt_completion: Uses the raw user message without a chat template.
    - instruct_completion: Applies the tokenizer's chat template and adds
      an assistant generation prompt.

Evaluation reports are generated for both strategies and saved as text
files in EVAL_RESULTS. Each report contains the original prompt, the
model-generated solution, and the expected solution.
"""


import torch
from config import EVAL_RESULTS


def tokenize_prompt(
        tokenizer,
        user_message,
        use_chat_template,
):
    if use_chat_template:
        return tokenizer.apply_chat_template(
            [user_message],
            tokenize=True,
            add_generation_prompt=True,
            return_tensors="pt",
            return_dict=True,
        )

    return tokenizer(
        user_message["content"],
        return_tensors="pt",
    )


def create_report(
        model,
        tokenizer,
        dataset,
        name,
        max_new_tokens=256,
):
    model.eval()

    prompt_strategies = {
        "prompt_completion": False,
        "instruct_completion": True,
    }

    for strategy, use_chat_template in prompt_strategies.items():

        save_path = EVAL_RESULTS / f"{name}_{strategy}.txt"

        with open(save_path, mode="w", encoding="utf-8") as f:

            for sample in dataset:
                messages = sample["messages"]

                user_message = messages[0]
                expected_solution = messages[1]["content"]

                inputs = tokenize_prompt(
                    tokenizer=tokenizer,
                    user_message=user_message,
                    use_chat_template=use_chat_template,
                )

                with torch.no_grad():
                    outputs = model.generate(
                        **inputs,
                        max_new_tokens=max_new_tokens,
                        do_sample=False,
                        pad_token_id=tokenizer.eos_token_id,
                    )

                input_length = inputs["input_ids"].shape[1]

                decoded = tokenizer.decode(
                    outputs[0, input_length:],
                    skip_special_tokens=True,
                )

                f.write("*" * 40 + "\n")
                f.write("Entered prompt:\n")
                f.write(user_message["content"] + "\n\n")

                f.write("Generated solution:\n")
                f.write(decoded.strip() + "\n\n")

                f.write("Expected solution:\n")
                f.write(expected_solution.strip() + "\n\n")

        print(f"Saved report to: {save_path}")