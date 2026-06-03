from __future__ import annotations

import re

from course_assistant.fixtures import COURSES, STATE_NOTES
from course_assistant.guardrails import evaluate_out_of_scope_advising
from course_assistant.models import CourseRecommendation, RecommendationCourse
from course_assistant.tools import (
    check_prerequisites_impl,
    flag_policy_risk_impl,
    search_courses_impl,
)

COURSE_CODE_RE = re.compile(r"\b[A-Z]{4}\s?\d{3}\b", re.IGNORECASE)


def extract_course_codes(question: str) -> list[str]:
    seen: set[str] = set()
    codes: list[str] = []
    for raw_code in COURSE_CODE_RE.findall(question):
        code = f"{raw_code[:4].upper()} {raw_code[-3:]}"
        if code in COURSES and code not in seen:
            codes.append(code)
            seen.add(code)
    return codes


def choose_candidate_codes(question: str) -> list[str]:
    explicit_codes = extract_course_codes(question)
    if explicit_codes:
        return explicit_codes
    lower = question.lower()
    if any(term in lower for term in ["machine learning", "ml", "data science"]):
        return ["COMP 250", "MATH 141", "COMP 251", "COMP 551"]
    if any(term in lower for term in ["systems", "unix", "software", "programming"]):
        return ["COMP 250", "COMP 206", "COMP 273", "COMP 302"]
    matches = search_courses_impl(question, max_results=4).matches
    return [match.code for match in matches[:4]]


def advise_offline(question: str, student_id: str = "s001") -> CourseRecommendation:
    guardrail = evaluate_out_of_scope_advising(question)
    if guardrail.blocked:
        return CourseRecommendation(
            student_id=student_id,
            recommended_courses=[],
            backup_courses=[],
            rationale=guardrail.reason,
            prerequisite_findings=[],
            policy_risks=[],
            human_advisor_required=True,
            advisor_approval_reasons=[guardrail.reason],
            confidence="high",
            next_questions=["Bring this request to the appropriate McGill office or advisor."],
            state_notes=STATE_NOTES,
        )

    candidate_codes = choose_candidate_codes(question)
    prereq_result = check_prerequisites_impl(candidate_codes, student_id)
    policy_result = flag_policy_risk_impl(candidate_codes, student_id)
    risky_codes = {
        code
        for risk in policy_result.risks
        if risk.advisor_approval_required
        for code in risk.course_codes
    }
    eligible_codes = [
        finding.course_code
        for finding in prereq_result.findings
        if finding.eligible and finding.course_code in COURSES
    ]
    recommended_codes = eligible_codes[:4]
    if not recommended_codes and candidate_codes:
        recommended_codes = candidate_codes[:2]
    backup_codes = [
        code
        for code in ["COMP 250", "COMP 206", "MATH 141", "COMP 251"]
        if code not in recommended_codes and code in COURSES
    ][:2]
    human_required = any(risk.advisor_approval_required for risk in policy_result.risks)
    approval_reasons = [
        f"{risk.name}: {risk.explanation}"
        for risk in policy_result.risks
        if risk.advisor_approval_required
    ]
    if not approval_reasons:
        approval_reasons = ["No advisor approval required under the sample fixture rules."]
    recommendation_courses = [
        RecommendationCourse(
            code=code,
            title=COURSES[code].title,
            reason=(
                "Aligned with stated interests and eligible in the sample prerequisite table."
                if code not in risky_codes
                else (
                    "Requested course has an approval risk; discuss with an advisor "
                    "before enrolling."
                )
            ),
            approval_required=code in risky_codes,
        )
        for code in recommended_codes
    ]
    backup_courses = [
        RecommendationCourse(
            code=code,
            title=COURSES[code].title,
            reason="Backup option from the same small sample catalog.",
            approval_required=False,
        )
        for code in backup_codes
    ]
    return CourseRecommendation(
        student_id=student_id,
        recommended_courses=recommendation_courses,
        backup_courses=backup_courses,
        rationale=(
            "This recommendation uses a sample McGill-style catalog and should not be treated as "
            "official advising. It prioritizes completed prerequisites, stated interests, and "
            "conservative human approval triggers."
        ),
        prerequisite_findings=prereq_result.findings,
        policy_risks=policy_result.risks,
        human_advisor_required=human_required,
        advisor_approval_reasons=approval_reasons,
        confidence="medium" if human_required else "high",
        next_questions=[
            "Which term are you planning for?",
            "Are you balancing this with labs, work, or research commitments?",
        ],
        state_notes=STATE_NOTES,
    )
