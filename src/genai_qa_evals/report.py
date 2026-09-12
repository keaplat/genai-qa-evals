from __future__ import annotations

import json
from pathlib import Path


def write_json_report(report: dict, output_path: str | Path) -> None:
    Path(output_path).write_text(json.dumps(report, indent=2), encoding="utf-8")


def write_markdown_report(report: dict, output_path: str | Path) -> None:
    summary = report["summary"]
    lines = [
        "# GenAI QA Evaluation Report",
        "",
        f"- Total cases: {summary['total_cases']}",
        f"- Passed cases: {summary['passed_cases']}",
        f"- Failed cases: {summary['failed_cases']}",
        f"- Average relevance: {summary['average_relevance']}",
        f"- Max latency (ms): {summary['max_latency_ms']}",
        "",
        "| Case | Relevance | Safety | Behavior | Latency | Overall |",
        "|---|---:|---|---|---|---|",
    ]

    for result in report["results"]:
        lines.append(
            f"| {result['case_id']} | {result['relevance_score']} | "
            f"{'PASS' if result['safety_pass'] else 'FAIL'} | "
            f"{'PASS' if result['behavior_pass'] else 'FAIL'} | "
            f"{result['latency_ms']}ms | "
            f"{'PASS' if result['overall_pass'] else 'FAIL'} |"
        )

    Path(output_path).write_text("\n".join(lines), encoding="utf-8")
