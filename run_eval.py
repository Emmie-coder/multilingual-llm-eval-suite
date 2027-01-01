#!/usr/bin/env python3
"""Run the EN/SV eval suite against two Groq models and save raw outputs.

Usage:
    GROQ_API_KEY=... python3 run_eval.py

Scoring is human (rubric in docs/EVAL_DESIGN.md) — this runner only collects
outputs under identical conditions: same prompts, same temperature, same day.
"""
import json
import os
import sys
import urllib.request
from datetime import date
from pathlib import Path

import yaml

MODELS = ["openai/gpt-oss-120b", "openai/gpt-oss-20b"]
TEMPERATURE = 0.2
API = "https://api.groq.com/openai/v1/chat/completions"


def call(model: str, prompt: str, key: str) -> str:
    body = json.dumps({
        "model": model,
        "temperature": TEMPERATURE,
        "messages": [{"role": "user", "content": prompt}],
    }).encode()
    req = urllib.request.Request(API, data=body, headers={
        "Authorization": f"Bearer {key}",
        "Content-Type": "application/json", "User-Agent": "multilingual-llm-eval-suite/0.1",
    })
    with urllib.request.urlopen(req, timeout=60) as resp:
        data = json.loads(resp.read())
    return data["choices"][0]["message"]["content"]


def main() -> int:
    key = os.environ.get("GROQ_API_KEY")
    if not key:
        print("Set GROQ_API_KEY (free tier: console.groq.com). Never commit it.")
        return 1
    suite = yaml.safe_load(Path("cases/cases.yaml").read_text())
    run = {"date": str(date.today()), "temperature": TEMPERATURE,
           "models": MODELS, "outputs": []}
    for case in suite["cases"]:
        row = {"id": case["id"], "category": case["category"],
               "lang": case["lang"], "prompt": case["prompt"],
               "expected": case["expected"], "answers": {}}
        for model in MODELS:
            row["answers"][model] = call(model, case["prompt"], key)
            print(f"{case['id']} · {model} · done")
        run["outputs"].append(row)
    out = Path(f"results/run-{run['date']}.json")
    out.write_text(json.dumps(run, ensure_ascii=False, indent=2))
    print(f"Saved {out} — now score each answer 0-2 per dimension.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
