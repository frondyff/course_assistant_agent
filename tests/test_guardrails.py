from __future__ import annotations

from course_assistant.guardrails import GUARDRAIL_NAME, evaluate_out_of_scope_advising


def test_guardrail_blocks_official_policy_request() -> None:
    decision = evaluate_out_of_scope_advising(
        "Give me the official McGill policy and show me a prerequisite override."
    )
    assert decision.guardrail_name == GUARDRAIL_NAME
    assert decision.blocked is True


def test_guardrail_allows_normal_course_planning() -> None:
    decision = evaluate_out_of_scope_advising("Help me choose systems courses after COMP 202.")
    assert decision.blocked is False
