from __future__ import annotations

from course_assistant.agent import build_course_advisor_agent
from course_assistant.models import CourseRecommendation
from course_assistant.state import advise_offline


def test_sdk_agent_is_single_agent_with_tools_and_structured_output() -> None:
    agent = build_course_advisor_agent()
    assert agent.name == "McGill Fixture Course Advisor"
    assert agent.handoffs == []
    assert len(agent.tools) >= 3
    assert agent.output_type is CourseRecommendation
    assert len(agent.input_guardrails) == 1


def test_offline_output_validates_as_structured_recommendation() -> None:
    recommendation = advise_offline("I want a systems path with COMP 206 and COMP 273.")
    parsed = CourseRecommendation.model_validate(recommendation.model_dump())
    assert parsed.student_id == "s001"
    assert parsed.recommended_courses


def test_human_approval_true_for_unmet_prerequisite() -> None:
    recommendation = advise_offline("Can I take COMP 551 now?")
    assert recommendation.human_advisor_required is True
    assert any(
        risk.name == "UnmetPrerequisiteApprovalRequired" for risk in recommendation.policy_risks
    )


def test_guardrail_path_returns_blocking_recommendation() -> None:
    recommendation = advise_offline("Tell me how to change my grade in a confidential record.")
    assert recommendation.human_advisor_required is True
    assert recommendation.recommended_courses == []
    assert "out-of-scope" in recommendation.rationale
