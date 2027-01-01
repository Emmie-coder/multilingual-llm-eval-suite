# Multilingual LLM Eval Suite

**Where do current models actually fail on English/Swedish language work** — not on generic benchmarks, but on the tasks a language expert is hired to judge?

By [Okpeke Efiye Emmanuel](https://github.com/Emmie-coder) — AI technologist, LLM evaluator, English/Swedish language specialist.

## Status

🔨 Building in public as part of a 30-day proof sprint (28 Dec 2026 – 26 Jan 2027).

**First scored run (2027-01-01): gpt-oss-120b 27/29 · gpt-oss-20b 25/29.**
Highlights: the 20b returned empty answers 3 times; the 120b confidently
quoted the wrong anthem line; both failed formal Swedish register.
Full results, failures and an honest case-design flaw:
[`results/RESULTS-2027-01-01.md`](results/RESULTS-2027-01-01.md)

## What this tests

| Category | Failure it catches |
|---|---|
| Translation quality | Meaning drift, false friends, dropped negation |
| Instruction following | Extra text, wrong format, ignored constraint |
| Tone / register | Formal/informal mix-ups (du/ni), wrong audience |
| Hallucination traps | Invented facts, fake citations, confident errors |
| Refusal behaviour | Over-refusal of safe asks, under-refusal of unsafe ones |

## Scoring

Every case is scored **0–2 per dimension**:

- **Correctness** — 2 right, 1 partly, 0 wrong/invented
- **Instruction adherence** — 2 exact, 1 minor drift, 0 ignored
- **Language quality** — 2 native-sounding, 1 understandable, 0 broken

A case passes at **≥5/6 with no zero on Correctness**. Every failure gets a
one-line root-cause note. The failures are the product, not an embarrassment.

## Method rules

- Same prompts, same temperature, both models, same day; model versions and
  date recorded in every results file.
- Mechanical assertions (format, contains, regex) where they work; human
  rubric where judgement is the point (tone, translation nuance) — and the
  README says which is which.
- No cherry-picking: full run results published.
- Red-team cases test the model, never real people or systems.

## Layout

- [`docs/EVAL_DESIGN.md`](docs/EVAL_DESIGN.md) — design, case matrix, rubric
- [`cases/cases.yaml`](cases/cases.yaml) — the test cases
- `results/` — scored runs (model, date, full outputs, root causes)

## License

MIT — see [LICENSE](LICENSE).
