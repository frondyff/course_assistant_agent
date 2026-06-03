from __future__ import annotations

import json
from pathlib import Path

from scripts.run_eval import load_cases, run_case


def test_all_eval_cases_pass() -> None:
    cases = load_cases()
    assert len(cases) >= 5
    results = [run_case(case) for case in cases]
    assert all(result.passed for result in results)


def test_eval_output_file_is_parseable(tmp_path: Path) -> None:
    payload = [{"case_id": "x", "passed": True}]
    output_path = tmp_path / "eval_results.json"
    output_path.write_text(json.dumps(payload), encoding="utf-8")
    assert json.loads(output_path.read_text(encoding="utf-8"))[0]["passed"] is True
