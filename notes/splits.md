# Splitting the dataset into train and validation

- A representative subset of samples from the original dataset have been manually hand-picked
- These samples were excluded from the training set to prevent data leakage
- The validation set consists exclusively of these selected samples
- **Representativeness and diversity** is prioritized across different Python concepts and problem types
- Overly easy examples that the base model would likely already solve correctly were avoided

### Example 1: Stack

Implement class Stack, backed by a list, with these methods:
- `__init__(self) -> None`: create an empty stack.
- `push(self, item: int) -> None`: add item to the top.
- `pop(self) -> int`: remove and return the top item.
- `peek(self) -> int`: return the top item without removing it.
- `is_empty(self) -> bool`
- `size(self) -> int`: the number of items.

Raise `IndexError` from `pop` and `peek` when the stack is empty.

### Example 2: Point

Implement a dataclass `Point` with the float fields `x: float` and `y: float` and this method:
- `distance_to(self, other: "Point") -> float`: return the Euclidean distance to another Point.

### Example 3: count_calls

Implement `count_calls(func: Callable[..., Any]) -> Callable[..., Any]`. Write a decorator that counts how many times the decorated function has been called and exposes the count as a `calls` attribute on the wrapper. Preserve the function metadata with `functools.wraps`.

### Example 4: Longest Common Subsequence

Implement `lcs_length(a: str, b: str) -> int`. Return the length of the longest common subsequence of `a` and `b` using a dynamic programming table.

### Example 5: Topological Sort

Implement `topological_sort(graph: dict[str, list[str]]) -> list[str]`. Use Kahn's algorithm on `graph`, which maps each node to the list of nodes it points to. Return the nodes in topological order, or an empty list if the graph has a cycle.

### Example 6: Merge Intervals

Implement `merge_intervals(intervals: list[list[int]]) -> list[list[int]]`. Merge all overlapping intervals in a list of `[start, end]` pairs and return the merged intervals sorted by start.