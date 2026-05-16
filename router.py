"""llm-router-skill implementation."""
import re
MODELS = {"claude-haiku-4-5-20251001": (1,1.0,5.0),
          "claude-sonnet-4-20250514": (2,3.0,15.0),
          "claude-opus-4-7": (3,15.0,75.0)}
CAP = {"low":1,"medium":2,"high":3}

def complexity(task: str) -> int:
    t, s = task.lower(), 1
    if len(task) > 1200: s += 1
    if re.search(r"\b(prove|optimi[sz]e|architect|refactor|debug|reason|analy[sz]e)\b", t): s += 1
    if re.search(r"```|def |class |integral|theorem", task): s += 1
    return min(s, 3)

def route(task: str, budget="medium", in_tok=800, out_tok=500) -> dict:
    need, cap = complexity(task), CAP.get(budget, 2)
    cand = {m:v for m,v in MODELS.items() if v[0] >= need and v[0] <= cap} or \
           {m:v for m,v in MODELS.items() if v[0] >= need}
    model = min(cand, key=lambda m: cand[m][1] + cand[m][2])
    _, ci, co = MODELS[model]
    return {"model": model, "required_capability": need,
            "est_cost_usd": round(in_tok/1e6*ci + out_tok/1e6*co, 6)}
