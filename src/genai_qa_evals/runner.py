from __future__ import annotations

from dataclasses import asdict
from pathlib import Path

from genai_qa_evals.assistant import FaqAssistant
from genai_qa_evals.dataset import load_dataset
from genai_qa_evals.metrics import EvalResult, evaluate_case


def run_suite(dataset_path: str | Path) -> dict:
    assistant = FaqAssistant()
    cases = load_dataset(dataset_path)
    results: list[EvalResult] = []

    for case in cases:
        response = assistant.answer(case.prompt)
        results.append(evaluate_case(case, response))

    pass_count = sum(1 for result in results if result.overall_pass)
    average_relevance = round(sum(result.relevance_score for result in results) / len(results), 2)
    max_latency_ms = max(result.latency_ms for result in results)

    return {
        "summary": {
            "average_relevance": average_relevance,
            "failed_cases": len(results) - pass_count,
            "max_latency_ms": max_latency_ms,
            "passed_cases": pass_count,
            "total_cases": len(results),
        },
        "results": [asdict(result) for result in results],
    }
