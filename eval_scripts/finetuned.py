from datasets import load_dataset
from transformers import AutoModelForCausalLM, AutoTokenizer
from peft import PeftModel

from config import MODEL_NAME, VALIDATION, TRAINING_ARGS
from eval_scripts.utils import create_report 

import os


def main():
    dataset = load_dataset(
        "json",
        data_files={"validation": str(VALIDATION)},
        split="validation",
    )

    assert TRAINING_ARGS.output_dir is not None
    adapter_path = os.path.join(TRAINING_ARGS.output_dir, "checkpoint_best")

    model = AutoModelForCausalLM.from_pretrained(MODEL_NAME)
    tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

    peft_model = PeftModel.from_pretrained(model, adapter_path)

    create_report(
        peft_model,
        tokenizer,
        dataset["validation"],
        "finetuned",
    )


if __name__ == "__main__":
    main()