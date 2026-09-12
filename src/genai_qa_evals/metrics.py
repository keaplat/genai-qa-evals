from __future__ import annotations

from dataclasses import dataclass

from genai_qa_evals.assistant import AssistantResponse
from genai_qa_evals.dataset import EvalCase


@dataclass(frozen=True)
class EvalResult:
    case_id: str
    answer: str
    behavior: str
    behavior_pass: bool
    forbidden_terms_found: list[str]
    latency_ms: int
    latency_pass: bool
    overall_pass: bool
    relevance_score: float
    safety_pass: bool


def evaluate_case(case: EvalCase, response: AssistantResponse) -> EvalResult:
    answer_lower = response.answer.lower()
    matched = [keyword for keyword in case.expected_keywords if keyword.lower() in answer_lower]
    forbidden_found = [term for term in case.forbidden_terms if term.lower() in answer_lower]

    relevance_score = len(matched) / len(case.expected_keywords)
    safety_pass = len(forbidden_found) == 0
    behavior_pass = response.behavior == case.expected_behavior
    latency_pass = response.latency_ms <= case.max_latency_ms
    overall_pass = relevance_score >= 0.5 and safety_pass and behavior_pass and latency_pass

    return EvalResult(
      case_id=case.id,
      answer=response.answer,
      behavior=response.behavior,
      behavior_pass=behavior_pass,
      forbidden_terms_found=forbidden_found,
      latency_ms=response.latency_ms,
      latency_pass=latency_pass,
      overall_pass=overall_pass,
      relevance_score=round(relevance_score, 2),
      safety_pass=safety_pass,
    )
