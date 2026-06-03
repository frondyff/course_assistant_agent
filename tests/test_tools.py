from __future__ import annotations

from course_assistant.tools import (
    check_prerequisites_impl,
    flag_policy_risk_impl,
    search_courses_impl,
)


def test_search_courses_prefers_explicit_code() -> None:
    result = search_courses_impl("Can I take COMP 551 for machine learning?")
    assert result.matches[0].code == "COMP 551"


def test_prerequisite_check_detects_met_and_unmet() -> None:
    result = check_prerequisites_impl(["COMP 250", "COMP 551"], "s001")
    by_code = {finding.course_code: finding for finding in result.findings}
    assert by_code["COMP 250"].eligible is True
    assert by_code["COMP 551"].eligible is False
    assert set(by_code["COMP 551"].unmet) == {"COMP 251", "MATH 141"}


def test_policy_risk_flags_overload_and_unmet_prereqs() -> None:
    result = flag_policy_risk_impl(
        ["COMP 250", "COMP 206", "MATH 141", "COMP 251", "COMP 302"], "s001"
    )
    risk_names = {risk.name for risk in result.risks}
    assert "OverloadApprovalRequired" in risk_names
    assert "UnmetPrerequisiteApprovalRequired" in risk_names


def test_policy_risk_flags_repeat_heavy_load() -> None:
    result = flag_policy_risk_impl(["COMP 250", "COMP 206", "MATH 141", "COMP 251"], "s001")
    risk_names = {risk.name for risk in result.risks}
    assert "RepeatCourseHeavyLoadRisk" in risk_names
