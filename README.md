# llm-router-skill

Claude Skill: Picks the cheapest capable LLM by task type, complexity, and cost budget.

## Install

```bash
pip install -r requirements.txt
cp .env.example .env
```

## Use as a Claude Skill

Copy this folder into your Claude skills dir (e.g. `~/.claude/skills/llm-router-skill`). Claude reads `SKILL.md` and invokes it when the task matches.

## Files
- `SKILL.md` — skill manifest
- implementation `.py` — working code
- `example.py` — runnable demo

Model: `claude-sonnet-4-20250514`.

## License

MIT
