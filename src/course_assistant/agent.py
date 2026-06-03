from __future__ import annotations

import os

from agents import Agent, Runner

from course_assistant.guardrails import out_of_scope_advising_guardrail
from course_assistant.models import CourseRecommendation
from course_assistant.tools import check_prerequisites, flag_policy_risk, search_courses

AGENT_INSTRUCTIONS = """
You are a single course-advising agent for a sample McGill-style advising exercise.
Use only the provided fixtures and tools. Do not claim to know official McGill rules.
Always call the tools before recommending courses:
1. search_courses to find relevant catalog entries.
2. check_prerequisites for any course you may recommend.
3. flag_policy_risk before finalizing.

Return a CourseRecommendation structured object. Set human_advisor_required to true when
any tool reports advisor approval, unmet prerequisites, overload risk, advanced-course risk,
or repeat-course heavy-load risk. Keep the recommendation concise and evidence-backed.
"""


def build_course_advisor_agent() -> Agent[None]:
    return Agent(
        name="McGill Fixture Course Advisor",
        model=os.getenv("OPENAI_MODEL", "gpt-5-nano"),
        instructions=AGENT_INSTRUCTIONS,
        tools=[search_courses, check_prerequisites, flag_policy_risk],
        input_guardrails=[out_of_scope_advising_guardrail],
        output_type=CourseRecommendation,
    )


async def run_live_agent(question: str, student_id: str = "s001") -> CourseRecommendation:
    if not os.getenv("OPENAI_API_KEY"):
        raise RuntimeError("Set OPENAI_API_KEY before running the live OpenAI Agents SDK path.")
    prompt = f"student_id={student_id}\nrequest={question}"
    result = await Runner.run(build_course_advisor_agent(), prompt)
    final_output = result.final_output
    if not isinstance(final_output, CourseRecommendation):
        return CourseRecommendation.model_validate(final_output)
    return final_output
