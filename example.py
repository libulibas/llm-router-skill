"""Example (no API key needed)."""
from router import route
for t,b in [("translate hi","low"),
            ("refactor and prove correctness of this module","high")]:
    print(t, "->", route(t, b))
