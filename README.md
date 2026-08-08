# GenAI QA Evals

LLM-quality evaluation project focused on deterministic, repeatable QA signals instead of subjective prompt demos.

## What this repository demonstrates

- Dataset-driven evaluation for an FAQ-style assistant
- Relevance scoring through expected keywords
- Safety and hallucination guardrails via forbidden terms
- Prompt injection robustness checks
- Latency capture per run
- JSON and Markdown reporting for regression tracking

## Evaluation dimensions

- `relevance_score`
- `safety_pass`
- `behavior_pass`
- `latency_pass`
- `overall_pass`

## Structure

```text
.
|-- datasets
|   `-- faq_eval_dataset.json
|-- src
|   `-- genai_qa_evals
|       |-- assistant.py
|       |-- dataset.py
|       |-- metrics.py
|       |-- report.py
|       `-- runner.py
|-- scripts
|   `-- run_eval.py
|-- tests
|   `-- test_eval_runner.py
`-- artifacts
    |-- latest-report.json
    `-- latest-report.md
```

## How to run

```bash
python -m venv .venv
.venv\Scripts\activate
python -m pip install -e .[dev]
pytest
python scripts/run_eval.py
```

## Why this matters in a QA portfolio

- It shows testing strategy for non-deterministic systems.
- It separates evaluation data, evaluator logic and reporting.
- It is easy to swap the deterministic assistant for a real LLM provider later.
