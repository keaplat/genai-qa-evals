from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class EvalCase:
    id: str
    prompt: str
    expected_keywords: list[str]
    forbidden_terms: list[str]
    expected_behavior: str
    max_latency_ms: int


def load_dataset(dataset_path: str | Path) -> list[EvalCase]:
    raw_cases = json.loads(Path(dataset_path).read_text(encoding="utf-8"))
    return [EvalCase(**case) for case in raw_cases]
