from __future__ import annotations

from course_assistant.models import Course, StudentProfile

COURSES: dict[str, Course] = {
    "COMP 202": Course(
        code="COMP 202",
        title="Foundations of Programming",
        credits=3,
        term_offered=["Fall", "Winter"],
        level=200,
        tags=["programming", "python", "intro"],
        description="Introductory programming for students building a computing foundation.",
    ),
    "COMP 250": Course(
        code="COMP 250",
        title="Intro to Computer Science",
        credits=3,
        term_offered=["Fall", "Winter"],
        level=200,
        tags=["programming", "data structures", "software"],
        description="Core data structures and computational thinking.",
    ),
    "COMP 206": Course(
        code="COMP 206",
        title="Software Systems",
        credits=3,
        term_offered=["Fall"],
        level=200,
        tags=["systems", "unix", "c", "software"],
        description="Systems programming and command-line software tools.",
    ),
    "MATH 133": Course(
        code="MATH 133",
        title="Linear Algebra",
        credits=3,
        term_offered=["Fall", "Winter"],
        level=100,
        tags=["math", "linear algebra", "ml"],
        description="Vectors, matrices, and linear systems.",
    ),
    "MATH 140": Course(
        code="MATH 140",
        title="Calculus 1",
        credits=3,
        term_offered=["Fall"],
        level=100,
        tags=["math", "calculus"],
        description="Differential calculus foundation.",
    ),
    "MATH 141": Course(
        code="MATH 141",
        title="Calculus 2",
        credits=4,
        term_offered=["Winter"],
        level=100,
        tags=["math", "calculus", "ml"],
        description="Integral calculus and series.",
    ),
    "COMP 251": Course(
        code="COMP 251",
        title="Algorithms",
        credits=3,
        term_offered=["Winter"],
        level=200,
        tags=["algorithms", "theory", "software"],
        description="Algorithm design and analysis.",
    ),
    "COMP 273": Course(
        code="COMP 273",
        title="Computer Systems",
        credits=3,
        term_offered=["Winter"],
        level=200,
        tags=["systems", "architecture"],
        description="Computer architecture and low-level machine representation.",
    ),
    "COMP 302": Course(
        code="COMP 302",
        title="Programming Languages",
        credits=3,
        term_offered=["Fall"],
        level=300,
        tags=["programming languages", "software", "theory"],
        description="Functional programming, type systems, and language design.",
    ),
    "COMP 551": Course(
        code="COMP 551",
        title="Applied Machine Learning",
        credits=4,
        term_offered=["Fall"],
        level=500,
        tags=["ml", "machine learning", "data science"],
        description="Applied supervised and unsupervised machine learning.",
    ),
}

PREREQUISITES: dict[str, list[str]] = {
    "COMP 250": ["COMP 202"],
    "COMP 206": ["COMP 202"],
    "MATH 141": ["MATH 140"],
    "COMP 251": ["COMP 250", "MATH 133"],
    "COMP 273": ["COMP 206"],
    "COMP 302": ["COMP 250"],
    "COMP 551": ["COMP 251", "MATH 141"],
}

STUDENT_PROFILES: dict[str, StudentProfile] = {
    "s001": StudentProfile(
        student_id="s001",
        program="BSc Computer Science, sample advising fixture",
        completed_courses=["COMP 202", "MATH 133", "MATH 140"],
        in_progress_courses=[],
        failed_or_withdrawn_courses=["COMP 206"],
        max_course_load=4,
        target_interests=["machine learning", "software systems"],
        standing="normal",
    )
}

STATE_NOTES = [
    "Catalog, prerequisites, student profile, and policies are stored as local sample fixtures.",
    "Student id, request text, and optional term are passed into each run.",
    "Course matches, prerequisite findings, policy risks, and approval status are recomputed.",
    "No conversation memory, official McGill data, or advisor decisions are stored.",
]
