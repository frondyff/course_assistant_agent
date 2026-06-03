from __future__ import annotations

import json
from datetime import UTC, datetime
from pathlib import Path

from agents import function_tool

from course_assistant.fixtures import COURSES, PREREQUISITES, STUDENT_PROFILES
from course_assistant.models import (
    CourseSearchHit,
    CourseSearchResult,
    PolicyRisk,
    PolicyRiskResult,
    PrerequisiteCheckResult,
    PrerequisiteFinding,
    Term,
)

TOOL_LOG_PATH: Path | None = None


def set_tool_log_path(path: Path | None) -> None:
    global TOOL_LOG_PATH
    TOOL_LOG_PATH = path
    if path is not None:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("", encoding="utf-8")


def _log_tool_call(name: str, payload: dict[str, object]) -> None:
    if TOOL_LOG_PATH is None:
        return
    record = {
        "timestamp": datetime.now(UTC).isoformat(),
        "tool": name,
        "payload": payload,
    }
    with TOOL_LOG_PATH.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(record, default=str) + "\n")


def _tokens(text: str) -> set[str]:
    cleaned = "".join(char.lower() if char.isalnum() else " " for char in text)
    return {part for part in cleaned.split() if part}


def search_courses_impl(
    query: str, term: Term | None = None, max_results: int = 5
) -> CourseSearchResult:
    query_terms = _tokens(query)
    scored: list[tuple[int, str, CourseSearchHit]] = []
    for code, course in COURSES.items():
        if term is not None and term not in course.term_offered:
            continue
        searchable = " ".join(
            [course.code, course.title, course.description, " ".join(course.tags)]
        )
        overlap = len(query_terms & _tokens(searchable))
        if code.lower() in query.lower():
            overlap += 5
        if overlap == 0 and query_terms:
            continue
        reason = (
            "matched course code"
            if code.lower() in query.lower()
            else "matched topic keywords"
        )
        scored.append(
            (
                -overlap,
                code,
                CourseSearchHit(
                    code=course.code,
                    title=course.title,
                    credits=course.credits,
                    term_offered=course.term_offered,
                    tags=course.tags,
                    match_reason=reason,
                ),
            )
        )
    ranked = [hit for _, _, hit in sorted(scored)[:max_results]]
    if not ranked:
        ranked = [
            CourseSearchHit(
                code=course.code,
                title=course.title,
                credits=course.credits,
                term_offered=course.term_offered,
                tags=course.tags,
                match_reason="fallback catalog option",
            )
            for course in list(COURSES.values())[:max_results]
        ]
    result = CourseSearchResult(query=query, term=term, matches=ranked)
    _log_tool_call("search_courses", result.model_dump())
    return result


def check_prerequisites_impl(course_codes: list[str], student_id: str) -> PrerequisiteCheckResult:
    student = STUDENT_PROFILES[student_id]
    completed = set(student.completed_courses) | set(student.in_progress_courses)
    findings: list[PrerequisiteFinding] = []
    for code in course_codes:
        prereqs = PREREQUISITES.get(code, [])
        met = [prereq for prereq in prereqs if prereq in completed]
        unmet = [prereq for prereq in prereqs if prereq not in completed]
        findings.append(
            PrerequisiteFinding(
                course_code=code,
                prerequisites=prereqs,
                met=met,
                unmet=unmet,
                eligible=not unmet,
            )
        )
    result = PrerequisiteCheckResult(student_id=student_id, findings=findings)
    _log_tool_call("check_prerequisites", result.model_dump())
    return result


def flag_policy_risk_impl(course_codes: list[str], student_id: str) -> PolicyRiskResult:
    student = STUDENT_PROFILES[student_id]
    risks: list[PolicyRisk] = []
    prereq_result = check_prerequisites_impl(course_codes, student_id)
    unmet_codes = [finding.course_code for finding in prereq_result.findings if finding.unmet]
    if len(course_codes) > student.max_course_load:
        risks.append(
            PolicyRisk(
                name="OverloadApprovalRequired",
                severity="blocker",
                course_codes=course_codes,
                advisor_approval_required=True,
                explanation=(
                    f"Requested {len(course_codes)} courses; fixture maximum is "
                    f"{student.max_course_load}."
                ),
            )
        )
    if unmet_codes:
        risks.append(
            PolicyRisk(
                name="UnmetPrerequisiteApprovalRequired",
                severity="blocker",
                course_codes=unmet_codes,
                advisor_approval_required=True,
                explanation=(
                    "At least one requested course has unmet prerequisites in the sample table."
                ),
            )
        )
    advanced_without_foundation = [
        code
        for code in course_codes
        if code in COURSES
        and COURSES[code].level >= 500
        and "COMP 251" not in student.completed_courses
    ]
    if advanced_without_foundation:
        risks.append(
            PolicyRisk(
                name="AdvancedCourseFoundationRisk",
                severity="warning",
                course_codes=advanced_without_foundation,
                advisor_approval_required=True,
                explanation="Advanced course requested before the fixture foundation is complete.",
            )
        )
    repeated_heavy = [
        code
        for code in course_codes
        if code in student.failed_or_withdrawn_courses
        and len(course_codes) >= student.max_course_load
    ]
    if repeated_heavy:
        risks.append(
            PolicyRisk(
                name="RepeatCourseHeavyLoadRisk",
                severity="warning",
                course_codes=repeated_heavy,
                advisor_approval_required=True,
                explanation=(
                    "A prior failed/withdrawn course is being repeated in a heavy course load."
                ),
            )
        )
    result = PolicyRiskResult(student_id=student_id, risks=risks)
    _log_tool_call("flag_policy_risk", result.model_dump())
    return result


@function_tool
def search_courses(
    query: str, term: Term | None = None, max_results: int = 5
) -> CourseSearchResult:
    """Search the sample McGill-style course catalog by topic, code, or term."""

    return search_courses_impl(query=query, term=term, max_results=max_results)


@function_tool
def check_prerequisites(course_codes: list[str], student_id: str) -> PrerequisiteCheckResult:
    """Check sample prerequisite eligibility for selected course codes."""

    return check_prerequisites_impl(course_codes=course_codes, student_id=student_id)


@function_tool
def flag_policy_risk(course_codes: list[str], student_id: str) -> PolicyRiskResult:
    """Flag sample advising policies that require human advisor approval."""

    return flag_policy_risk_impl(course_codes=course_codes, student_id=student_id)
