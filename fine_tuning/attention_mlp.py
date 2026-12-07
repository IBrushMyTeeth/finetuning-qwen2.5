import os
from config import MODEL_NAME, TRAIN, VALIDATION, TRAINING_ARGS
from fine_tuning.utils import prepare_sample

from datasets import load_dataset
from transformers import AutoModelForCausalLM, AutoTokenizer
from peft import LoraConfig, TaskType, get_peft_model
from trl.trainer.sft_trainer import SFTTrainer


def main():
    assert TRAINING_ARGS.output_dir is not None
    model = AutoModelForCausalLM.from_pretrained(MODEL_NAME)
    tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

    lora_config = LoraConfig(
        task_type=TaskType.CAUSAL_LM,
        target_modules=[
            "q_proj",
            "k_proj",
            "v_proj",
            "o_proj",
            "gate_proj",
            "up_proj",
            "down_proj",
        ],
        r=8,
        lora_alpha=16,
        lora_dropout=0.05
    )

    lora_model = get_peft_model(model, lora_config)

    ds = load_dataset(
        "json",
        data_files={"train": str(TRAIN), "validation": str(VALIDATION)},
    )
    ds = ds.map(prepare_sample, remove_columns=["messages"])

    trainer = SFTTrainer(
        model=lora_model,
        args=TRAINING_ARGS,
        train_dataset=ds["train"],
        eval_dataset=ds["validation"],
        processing_class=tokenizer,
    )

    trainer.train()

    trainer.save_model(
        os.path.join(TRAINING_ARGS.output_dir, "checkpoint_best")
    )

if __name__ == "__main__":
    main()