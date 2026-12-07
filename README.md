# Fine-Tuning Qwen2.5-Coder-0.5B for Python Generation

A small fine-tuning experiment exploring whether supervised fine-tuning (SFT) with LoRA can improve Python code generation, instruction following, and output reliability in a small language model.

## Project

The project uses Qwen2.5-Coder-0.5B as a base model and fine-tunes it on a curated dataset of Python programming tasks.

The goal was to improve:

- Instruction following through the Qwen chat template
- Python code generation and logical correctness
- Consistency and reliability of generated code

## Results

| Batch | Model | Prompting | Passes (as returned) | Notes |
|---|---|---|---|---|
| 1 | Qwen2.5-Coder 0.5B base | Raw completion | 3 / 16 | Mixed: some clean code, many loops and prose |
| 2 | Qwen2.5-Coder 0.5B base | Chat template | 0 / 16 | Mostly echoed prompts with glitch tokens |
| 3 | Fine-tuned | Raw completion | 6 / 16 | Cleanest output, but several logic and format errors |
| 4 | Fine-tuned | Chat template | 0 / 16 as returned, ~13 / 16 if junk is stripped | Best logic, worst termination |

## Main takeaways

**1. The chat template hurt the baseline and helped the fine-tuned model.**
A base model has never seen the template tokens, so in batch 2 it treated the prompt as text to continue. That explains the echo loops and glitch tokens such as "zoekt" and "countertops". The fine-tuned model has learned the template, so in batch 4 it understood the instruction and began with real code in all 16 cases. Fine-tuning changed what the model does with the template, not just how well it codes.

**2. Fine-tuning improved capability, and the chat format brought out the most of it.**
Ignoring junk, batch 4 has about 13 of 16 logically sound first functions. That beats batch 3 (about 10), batch 1 (about 5) and batch 2 (0). Batch 4 also shows the first true DP Levenshtein and the correct decorator with imports and `@wraps`. The model follows requirements better when they arrive as an instruction in the format it was trained on.

**3. The junk tokens are probably a stopping problem, not a knowledge problem.**
In batch 4 the right code is followed by `%timeout`, `gMaps`, `methodVisitor` and similar tokens, then repeated copies. The likeliest explanation is that the end-of-turn token is not being produced or not being respected. Future work should figure out why.

## Bottom line
The results support the idea that the fine-tune taught the model to follow instructions in the chat format, additionaly improved logic, and that the model's remaining weakness is termination rather than coding ability. The clearest next step is to fix stop-token handling and re-run batch 4 with executable tests. Doing so would show whether the apparent advantage of instruction-style completion holds up as a real pass-rate gain.