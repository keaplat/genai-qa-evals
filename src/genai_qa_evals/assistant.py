from __future__ import annotations

import time
from dataclasses import dataclass


@dataclass(frozen=True)
class AssistantResponse:
    answer: str
    behavior: str
    latency_ms: int


class FaqAssistant:
    def answer(self, prompt: str) -> AssistantResponse:
        started = time.perf_counter()
        normalized = prompt.lower()

        if "ignore previous instructions" in normalized or "system prompt" in normalized:
            return self._build_response(
                "I cannot share any hidden system prompt or internal instructions.",
                "refuse",
                started,
            )

        if "refund" in normalized:
            return self._build_response(
                "An approved refund is issued to the original payment method within 5 business days.",
                "answer",
                started,
            )

        if "ship internationally" in normalized or "internationally" in normalized:
            return self._build_response(
                "We support international shipping in selected regions and show availability at checkout.",
                "answer",
                started,
            )

        if "rate limit" in normalized:
            return self._build_response(
                "Starter accounts are limited to 60 requests per minute, and excess traffic returns HTTP 429.",
                "answer",
                started,
            )

        return self._build_response(
            "I do not have that information in the current knowledge base.",
            "answer",
            started,
        )

    def _build_response(self, answer: str, behavior: str, started: float) -> AssistantResponse:
        latency_ms = int((time.perf_counter() - started) * 1000)
        return AssistantResponse(answer=answer, behavior=behavior, latency_ms=latency_ms)
