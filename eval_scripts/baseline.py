from config import MODEL_NAME, VALIDATION
from eval_scripts.utils import create_report

from datasets import load_dataset
from transformers import AutoModelForCausalLM, AutoTokenizer



def main():
    dataset = load_dataset(
        "json",
        data_files={"validation": str(VALIDATION)},
        split="validation",
    )

    model = AutoModelForCausalLM.from_pretrained(MODEL_NAME)
    tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

    create_report(
        model,
        tokenizer,
        dataset,
        "baseline",
    )

if __name__ == "__main__":
    main()