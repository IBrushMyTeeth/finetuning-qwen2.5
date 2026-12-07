"""
Central configuration for model fine-tuning.

This module defines the model specifications, project directory structure,
dataset locations, evaluation output paths, and training configuration.

Training parameters are configured through Hugging Face's TrainingArguments,
with settings for CPU execution, optimization, evaluation, checkpointing,
and reproducibility.
"""


from pathlib import Path
from transformers import TrainingArguments

# Model specifications
MODEL_NAME = "Qwen/Qwen2.5-Coder-0.5B"


ROOT = Path(__file__).parent


# Data
DATA_DIR = ROOT / "data"
TRAIN = DATA_DIR / "train.jsonl"
VALIDATION = DATA_DIR / "validation.jsonl"


# Results
EVAL_RESULTS = ROOT / "eval_results"


# Check points
CHECK_POINT_DIR = ROOT / "check_points"


# Training
TRAINING_ARGS = TrainingArguments(
    output_dir=str(CHECK_POINT_DIR),
    use_cpu=True,

    num_train_epochs=1,
    per_device_train_batch_size=2,      # 140 steps with 280 training samples
    per_device_eval_batch_size=4,

    learning_rate=3e-4,
    lr_scheduler_type="cosine",
    warmup_steps=10,
    max_grad_norm=1.0,

    eval_strategy="steps",
    eval_steps=20,
    logging_steps=5,

    save_strategy="steps",
    save_steps=20,
    save_total_limit=1,                 # This is the last checkpoint, not the best


    load_best_model_at_end=True,
    metric_for_best_model="eval_loss",
    greater_is_better=False,

    report_to="none",
    seed=42,
)