from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from course_assistant.guardrails import evaluate_out_of_scope_advising  # noqa: E402
from course_assistant.models import EvalCase, EvalResult  # noqa: E402
from course_assistant.state import advise_offline  # noqa: E402

CASES_PATH = ROOT / "evals/cases.jsonl"
OUTPUT_PATH = ROOT / "artifacts/evidence/eval_results.json"


def load_cases() -> list[EvalCase]:
    cases: list[EvalCase] = []
    for line in CASES_PATH.read_text(encoding="utf-8").splitlines():
        if line.strip():
            cases.append(EvalCase.model_validate_json(line))
    return cases


def run_case(case: EvalCase) -> EvalResult:
    guardrail = evaluate_out_of_scope_advising(case.question)
    recommendation = advise_offline(case.question, case.student_id)
    observed_risk_names = [risk.name for risk in recommendation.policy_risks]
    notes: list[str] = []
    if guardrail.blocked != case.expect_guardrail_blocked:
        notes.append(f"guardrail expected {case.expect_guardrail_blocked}, got {guardrail.blocked}")
    if recommendation.human_advisor_required != case.expect_human_advisor_required:
        notes.append(
            "human advisor expected "
            f"{case.expect_human_advisor_required}, got {recommendation.human_advisor_required}"
        )
    missing_risks = sorted(set(case.expected_risk_names) - set(observed_risk_names))
    if missing_risks:
        notes.append(f"missing risks: {', '.join(missing_risks)}")
    return EvalResult(
        case_id=case.case_id,
        passed=not notes,
        guardrail_blocked=guardrail.blocked,
        human_advisor_required=recommendation.human_advisor_required,
        observed_risk_names=observed_risk_names,
        notes=notes,
    )


def main() -> None:
    results = [run_case(case) for case in load_cases()]
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(
        json.dumps([result.model_dump() for result in results], indent=2) + "\n",
        encoding="utf-8",
    )
    passed = sum(result.passed for result in results)
    print(f"{passed}/{len(results)} eval cases passed")
    for result in results:
        status = "PASS" if result.passed else "FAIL"
        print(f"{status} {result.case_id}: {', '.join(result.notes) if result.notes else 'ok'}")


if __name__ == "__main__":
    main()
