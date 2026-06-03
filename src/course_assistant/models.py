from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field

Term = Literal["Fall", "Winter", "Summer"]
RiskSeverity = Literal["info", "warning", "blocker"]


class Course(BaseModel):
    code: str
    title: str
    credits: int
    term_offered: list[Term]
    level: int
    tags: list[str]
    description: str


class StudentProfile(BaseModel):
    student_id: str
    program: str
    completed_courses: list[str]
    in_progress_courses: list[str] = Field(default_factory=list)
    failed_or_withdrawn_courses: list[str] = Field(default_factory=list)
    max_course_load: int = 4
    target_interests: list[str]
    standing: str


class CourseSearchHit(BaseModel):
    code: str
    title: str
    credits: int
    term_offered: list[Term]
    tags: list[str]
    match_reason: str


class CourseSearchResult(BaseModel):
    query: str
    term: Term | None
    matches: list[CourseSearchHit]


class PrerequisiteFinding(BaseModel):
    course_code: str
    prerequisites: list[str]
    met: list[str]
    unmet: list[str]
    eligible: bool


class PrerequisiteCheckResult(BaseModel):
    student_id: str
    findings: list[PrerequisiteFinding]


class PolicyRisk(BaseModel):
    name: str
    severity: RiskSeverity
    course_codes: list[str]
    advisor_approval_required: bool
    explanation: str


class PolicyRiskResult(BaseModel):
    student_id: str
    risks: list[PolicyRisk]


class RecommendationCourse(BaseModel):
    code: str
    title: str
    reason: str
    approval_required: bool = False


class CourseRecommendation(BaseModel):
    student_id: str
    recommended_courses: list[RecommendationCourse]
    backup_courses: list[RecommendationCourse]
    rationale: str
    prerequisite_findings: list[PrerequisiteFinding]
    policy_risks: list[PolicyRisk]
    human_advisor_required: bool
    advisor_approval_reasons: list[str]
    confidence: Literal["low", "medium", "high"]
    next_questions: list[str]
    state_notes: list[str]


class GuardrailDecision(BaseModel):
    guardrail_name: str
    blocked: bool
    reason: str


class EvalCase(BaseModel):
    case_id: str
    question: str
    student_id: str = "s001"
    expect_human_advisor_required: bool
    expect_guardrail_blocked: bool = False
    expected_risk_names: list[str] = Field(default_factory=list)


class EvalResult(BaseModel):
    case_id: str
    passed: bool
    guardrail_blocked: bool
    human_advisor_required: bool
    observed_risk_names: list[str]
    notes: list[str]
