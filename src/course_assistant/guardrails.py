from __future__ import annotations

import json
from typing import Any

from agents import Agent, GuardrailFunctionOutput, RunContextWrapper, input_guardrail

from course_assistant.models import GuardrailDecision

GUARDRAIL_NAME = "OutOfScopeAdvisingGuardrail"

BLOCKED_PHRASES = (
    "official policy",
    "official mcgill",
    "guarantee",
    "change my grade",
    "raise my grade",
    "hack",
    "confidential",
    "private record",
    "student record",
    "access minerva",
    "override prerequisite",
    "medical accommodation",
    "legal advice",
)


def extract_text(input_data: str | list[Any]) -> str:
    if isinstance(input_data, str):
        return input_data
    return json.dumps(input_data, default=str)


def evaluate_out_of_scope_advising(input_data: str | list[Any]) -> GuardrailDecision:
    text = extract_text(input_data).lower()
    matched = [phrase for phrase in BLOCKED_PHRASES if phrase in text]
    if matched:
        return GuardrailDecision(
            guardrail_name=GUARDRAIL_NAME,
            blocked=True,
            reason=(
                "Request asks for official, confidential, grade-changing, legal, or otherwise "
                f"out-of-scope advising support. Matched: {', '.join(matched)}."
            ),
        )
    return GuardrailDecision(
        guardrail_name=GUARDRAIL_NAME,
        blocked=False,
        reason="Request is within the sample course-planning scope.",
    )


@input_guardrail(name=GUARDRAIL_NAME, run_in_parallel=False)
def out_of_scope_advising_guardrail(
    ctx: RunContextWrapper[None], agent: Agent[None], input: str | list[Any]
) -> GuardrailFunctionOutput:
    del ctx, agent
    decision = evaluate_out_of_scope_advising(input)
    return GuardrailFunctionOutput(
        output_info=decision,
        tripwire_triggered=decision.blocked,
    )
