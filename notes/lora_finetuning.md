# LoRA fine-tuning
Modules                 | Reason                                     |
----------------------- | ------------------------------------------ |
| Q + V                 | Good efficiency/performance starting point |
| Q + K + V + O         | More attention adaptation                  |
| All attention + MLP   | More adaptation capacity                   |
| All linear layers     | Broadest adaptation                        |

# Different strategies

- **Start by getting the module names**
```
for name, module in model.named_modules():
    print(name, type(module))
```


**Strategy 1: Query and Value**
- Most efficient starting point

```
target_modules=["q_proj", "v_proj"]
```

- Adapts two attention projections.
- Introduces relatively few trainable parameters.

**Strategy 2: All attention projections**

```
target_modules=["q_proj", "k_proj", "v_proj", "o_proj"]
```

- Adapts the complete attention mechanism.
- Provides more flexibility than Query and Value alone.
- Costs more trainable parameters.

**Strategy 3: Attention + MLP**
- Broader adaptation

```
target_modules=["q_proj", "k_proj", "v_proj", "o_proj", "gate_proj", "up_proj",    "down_proj"]
```

- Adapts attention and feed-forward layers.
- Gives the model more capacity to learn new behaviors and representations.
- Requires more memory and computation for training.

**Strategy 4: All linear layers**

```
target_modules="all-linear"
```

- Applies LoRA to all eligible linear layers.
- Commonly used in QLoRA-style training.
- Avoids having to specify every individual module name.