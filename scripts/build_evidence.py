from __future__ import annotations

import json
import sys
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "src"))

from course_assistant.models import EvalResult  # noqa: E402
from course_assistant.state import advise_offline  # noqa: E402
from course_assistant.tools import set_tool_log_path  # noqa: E402
from scripts.run_eval import load_cases, run_case  # noqa: E402

EVIDENCE_DIR = ROOT / "artifacts/evidence"


def build_transcripts() -> tuple[list[EvalResult], list[dict[str, object]], str]:
    EVIDENCE_DIR.mkdir(parents=True, exist_ok=True)
    set_tool_log_path(EVIDENCE_DIR / "tool_call_log.jsonl")
    results: list[EvalResult] = []
    examples: list[dict[str, object]] = []
    transcript_parts = ["# Run Transcripts", ""]
    for case in load_cases():
        result = run_case(case)
        recommendation = advise_offline(case.question, case.student_id)
        results.append(result)
        examples.append({"case_id": case.case_id, "recommendation": recommendation.model_dump()})
        transcript_parts.extend(
            [
                f"## {case.case_id}",
                "",
                f"Question: {case.question}",
                "",
                f"Eval passed: `{result.passed}`",
                "",
                "```json",
                recommendation.model_dump_json(indent=2),
                "```",
                "",
            ]
        )
    return results, examples, "\n".join(transcript_parts)


def main() -> None:
    results, examples, transcripts = build_transcripts()
    (EVIDENCE_DIR / "eval_results.json").write_text(
        json.dumps([result.model_dump() for result in results], indent=2) + "\n",
        encoding="utf-8",
    )
    (EVIDENCE_DIR / "recommendation_examples.json").write_text(
        json.dumps(examples, indent=2) + "\n",
        encoding="utf-8",
    )
    (EVIDENCE_DIR / "run_transcripts.md").write_text(transcripts + "\n", encoding="utf-8")
    rows = "\n".join(
        f"<tr><td>{escape(result.case_id)}</td><td>{result.passed}</td>"
        f"<td>{result.guardrail_blocked}</td><td>{result.human_advisor_required}</td>"
        f"<td>{escape(', '.join(result.observed_risk_names))}</td></tr>"
        for result in results
    )
    html = f"""<!doctype html>
<html lang="en">
<head><meta charset="utf-8"><title>Course Advisor Evidence</title></head>
<body>
<h1>McGill Course Advisor Evidence Packet</h1>
<p>This packet is generated from sample classroom fixtures, not official McGill data.</p>
<table border="1" cellpadding="6" cellspacing="0">
<thead><tr><th>Case</th><th>Passed</th><th>Guardrail Blocked</th>
<th>Advisor Required</th><th>Risks</th></tr></thead>
<tbody>{rows}</tbody>
</table>
</body>
</html>
"""
    (EVIDENCE_DIR / "report.html").write_text(html, encoding="utf-8")
    print(f"Wrote evidence packet to {EVIDENCE_DIR}")


if __name__ == "__main__":
    main()
