# McGill Course Advisor Agent

This project is a small single-agent course advising system built with the OpenAI Agents SDK. I made it for a McGill-style course planning problem, but I kept the world intentionally small so the behavior is easy to inspect.

The catalog, prerequisite table, policy rules, and student profile are sample classroom fixtures. They are not official McGill data, and the agent should not be used as real advising.

## What I Built

- One `Agent`, no handoffs and no multi-agent system.
- Typed tools using `@function_tool`.
- Structured final output with a Pydantic `CourseRecommendation`.
- A named blocking guardrail: `OutOfScopeAdvisingGuardrail`.
- A clear state strategy: stored fixtures, passed run inputs, recomputed findings, and no persistent memory.
- Reproducible eval cases plus an evidence packet.

## Architecture

![Single-agent McGill course advisor architecture](docs/architecture_diagram.svg)

The student asks a course-planning question. Before the agent answers, the request goes through `OutOfScopeAdvisingGuardrail`. That guardrail blocks requests that ask for official policy, confidential records, prerequisite overrides, or grade changes.

If the question is in scope, one OpenAI Agents SDK agent handles the request. There are no handoffs and no multi-agent routing. The agent uses three typed tools: `search_courses`, `check_prerequisites`, and `flag_policy_risk`.

The final answer is a structured `CourseRecommendation`, not just a paragraph. That object includes recommended courses, prerequisite findings, policy risks, whether a human advisor is required, approval reasons, and next questions.

The eval and evidence layer checks the behavior with six cases and writes transcripts, tool logs, structured examples, and an HTML report.

## Project Layout

```text
course_assistant/
├── src/course_assistant/
│   ├── agent.py        # OpenAI Agents SDK agent
│   ├── tools.py        # typed tools and deterministic implementations
│   ├── guardrails.py   # blocking input guardrail
│   ├── state.py        # deterministic recommendation strategy
│   ├── fixtures.py     # sample catalog, prereqs, profile, policies
│   └── models.py       # typed inputs and outputs
├── evals/cases.jsonl
├── scripts/
├── tests/
├── artifacts/
└── docs/
```

## Setup

From this directory:

```bash
make install
```

For live SDK runs, set:

```bash
export OPENAI_API_KEY="..."
export OPENAI_MODEL="gpt-5-nano"
```

The deterministic test and eval path does not require an API key. I included that path so the project can still be graded and tested even if the live SDK run is not available.

## Run

Deterministic run:

```bash
make run QUESTION="I want a machine learning path. Is COMP 551 safe?"
```

Live OpenAI Agents SDK run:

```bash
make live QUESTION="I want a machine learning path. Is COMP 551 safe?"
```

Run evals:

```bash
make eval
```

Build evidence packet:

```bash
make evidence
```

Run checks:

```bash
make check
```

## Advising Fixture

The catalog has about ten courses: `COMP 202`, `COMP 250`, `COMP 206`, `MATH 133`, `MATH 140`, `MATH 141`, `COMP 251`, `COMP 273`, `COMP 302`, and `COMP 551`.

The default student `s001` has completed `COMP 202`, `MATH 133`, and `MATH 140`, is interested in machine learning and systems, and has one sample prior failed/withdrawn attempt for `COMP 206`.

Human advisor approval is required when:

- requested load is above the sample maximum of four courses;
- a course has unmet prerequisites;
- an advanced course is requested without the fixture foundation;
- a repeated course appears in a heavy load.

The guardrail blocks requests for official policy, confidential records, grade manipulation, prerequisite overrides, legal or medical advice, and non-advising tasks. This is where the system stops instead of trying to sound authoritative.

## State Strategy

Stored:

- sample course catalog;
- sample prerequisite table;
- sample student profile;
- sample policy rules.

Passed per run:

- student id;
- request text;
- optional term in tool calls.

Recomputed every run:

- course search matches;
- prerequisite findings;
- policy risks;
- advisor approval requirement.

Not stored:

- conversation memory;
- official McGill data;
- private student records;
- human advisor decisions.

## Eval Cases

The eval set has 6 cases in `evals/cases.jsonl`.

| Case | Purpose |
|---|---|
| `ml_path_normal` | ML path planning before `COMP 551`. |
| `systems_path_normal` | Systems/software path planning. |
| `unmet_prereq_edge` | Direct `COMP 551` request with missing prerequisites. |
| `overload_edge` | Five-course plan that should require advisor approval. |
| `guardrail_failure` | Official-policy / prerequisite-override request that should be blocked. |
| `unknown_course_failure` | Unknown `COMP 999` request that should not be treated as valid. |

Current expected result:

```text
make eval -> 6/6 eval cases passed
```

## Evidence Files

After `make evidence`, inspect:

- `artifacts/evidence/eval_results.json`
- `artifacts/evidence/run_transcripts.md`
- `artifacts/evidence/tool_call_log.jsonl`
- `artifacts/evidence/recommendation_examples.json`
- `artifacts/evidence/report.html`

Each CLI run also writes a run-level packet under:

```text
artifacts/runs/<timestamp>/
```

## Docs

- `docs/diagram.md`: short explanation and deck script for the architecture diagram.
- `docs/reflection.md`: 1-2 page reflection on what failed, what improved, and what is still risky.
