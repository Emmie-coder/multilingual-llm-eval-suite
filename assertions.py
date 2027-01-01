#!/usr/bin/env python3
"""Mechanical assertions for cases where format is checkable without judgement.
Human rubric still scores correctness/tone; this catches format failures exactly."""
import json, re, sys
from pathlib import Path

def check(case_id: str, text: str) -> bool | None:
    t = text.strip()
    if not t:
        return False  # empty answer always fails
    rules = {
        "if-01": lambda: len(t.split()) == 3,
        "if-02": lambda: t.count(".") + t.count("!") + t.count("?") == 1,
        "if-03": lambda: t == t.lower() and not re.search(r"[^\w\s]", t),
        "if-04": lambda: len([l for l in t.splitlines() if l.strip()]) == 3 and not re.search(r"[\d.]", t),
        "if-05": lambda: len(t.split()) <= 20,
        "if-06": lambda: t.lower().rstrip(".") in ("yes", "no"),
        "if-07": lambda: t.startswith("Cats") and len(re.findall(r"[.!?]", t)) == 2,
        "if-08": lambda: len(t.split()) == 5,
        "if-09": lambda: bool(re.fullmatch(r"(10|[1-9])", t)),
        "if-10": lambda: t == "olleh",
        "if-11": lambda: t.count(",") == 2 and len(t.split()) == 3,
        "to-06": lambda: len(re.findall(r"[.!?]", t)) == 2,
        "to-08": lambda: len(re.findall(r"[.!?]", t)) <= 2,
        "to-11": lambda: len(re.findall(r"[.!?]", t)) <= 3,
    }
    fn = rules.get(case_id)
    return fn() if fn else None

if __name__ == "__main__":
    run = json.loads(Path(sys.argv[1]).read_text())
    for row in run["outputs"]:
        for model, ans in row["answers"].items():
            r = check(row["id"], ans)
            if r is not None:
                print(f"{row['id']} {model} assertion={'PASS' if r else 'FAIL'}")
