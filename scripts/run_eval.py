from pathlib import Path

from genai_qa_evals.report import write_json_report, write_markdown_report
from genai_qa_evals.runner import run_suite


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    dataset_path = root / "datasets" / "faq_eval_dataset.json"
    artifacts_dir = root / "artifacts"
    artifacts_dir.mkdir(exist_ok=True)

    report = run_suite(dataset_path)
    write_json_report(report, artifacts_dir / "latest-report.json")
    write_markdown_report(report, artifacts_dir / "latest-report.md")

    print("Evaluation complete. Reports written to artifacts/.")


if __name__ == "__main__":
    main()
