# Model Selection and Initial Assessment

**Qwen2.5-0.5B-Coder-Base** is selected as the starting model for this project.

Before fine-tuning, the base model is evaluated to establish a performance baseline. This initial assessment provides a reference point for measuring improvements and identifying changes resulting from the fine-tuning process. Without a clear understanding of the model's initial capabilities and limitations, it would be difficult to determine the effectiveness of subsequent modifications.

## Fine-Tuning Objectives

Supervised fine-tuning (SFT) using Low-Rank Adaptation (LoRA) is employed to improve the model's behavior in three key areas:

- **Instruction following:** Since the base model has not undergone instruction fine-tuning, one of the primary objectives is to teach it to interpret and follow project-specific coding instructions reliably.

- **Code-only generation:** The fine-tuned model is intended to generate clean, executable Python code without unnecessary explanations, comments, or conversational text. The goal is to produce outputs that can be used directly in a coding workflow.

- **Termination behavior:** The model should learn to recognize when a response is complete and terminate generation appropriately by producing the end-of-sequence (EOS) token. This helps prevent unnecessary or incomplete generation and ensures that outputs end at the appropriate point.