# Architecture Diagram

This diagram is for the deck and for explaining the project quickly.

![Single-agent McGill course advisor architecture](architecture_diagram.svg)

## How To Explain It

The student asks a course-planning question. Before the agent answers, the request goes through `OutOfScopeAdvisingGuardrail`. That guardrail blocks requests that ask for official policy, confidential records, prerequisite overrides, or grade changes.

If the question is in scope, one OpenAI Agents SDK agent handles the request. There are no handoffs and no multi-agent routing. The agent uses three typed tools: `search_courses`, `check_prerequisites`, and `flag_policy_risk`.

The final answer is a structured `CourseRecommendation`, not just a paragraph. That object includes recommended courses, prerequisite findings, policy risks, whether a human advisor is required, approval reasons, and next questions.

The eval and evidence layer checks the behavior with six cases and writes transcripts, tool logs, structured examples, and an HTML report.

## Short Deck Script

"This is a one-agent system. The student question first passes through a blocking guardrail. If it is in scope, the agent uses typed tools over a small McGill-style classroom fixture. The output is a structured recommendation object, so I can test whether the agent found prerequisite gaps, flagged policy risks, and required advisor approval. The evidence packet shows the eval cases, transcripts, and tool logs."
