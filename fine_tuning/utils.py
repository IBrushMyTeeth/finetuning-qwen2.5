"""
Dataset preprocessing utilities for supervised fine-tuning.

This module provides utilities for preparing conversational datasets
for use with TRL's SFTTrainer. Currently only consists of prepare_sample().

Each sample is expected to contain exactly two messages:
    1. A user message, used as the training prompt.
    2. An assistant message, used as the expected completion.

The messages are separated into "prompt" and "completion" fields to
support prompt-completion training with completion-only loss.
"""


def prepare_sample(sample):
    messages = sample["messages"]
    return {"prompt": messages[:1], "completion": messages[1:]}