---
name: llm-router-skill
description: Picks the cheapest capable LLM by task type, complexity, and cost budget.
---

# llm-router-skill

Picks the cheapest capable LLM by task type, complexity, and cost budget.

## When Claude should use this
When deciding which model to use or optimizing LLM spend.

## Usage

```python
from router import route
print(route('summarize a short email','low'))
```

Run the example: `python example.py`
