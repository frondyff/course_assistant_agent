from __future__ import annotations

import argparse
import asyncio
import json
from datetime import UTC, datetime
from pathlib import Path

from agents import InputGuardrailTripwireTriggered

from course_assistant.agent import run_live_agent
from course_assistant.guardrails import evaluate_out_of_scope_advising
from course_assistant.state import advise_offline
from course_assistant.tools import set_tool_log_path


def write_run_artifacts(
    recommendation_json: str, question: str, mode: str, output_dir: Path
) -> list[Path]:
    output_dir.mkdir(parents=True, exist_ok=True)
    recommendation_path = output_dir / "recommendation.json"
    transcript_path = output_dir / "transcript.md"
    recommendation_path.write_text(recommendation_json + "\n", encoding="utf-8")
    transcript_path.write_text(
        "\n".join(
            [
                "# Run Transcript",
                "",
                f"- mode: `{mode}`",
                f"- question: {question}",
                "",
                "```json",
                recommendation_json,
                "```",
            ]
        )
        + "\n",
        encoding="utf-8",
    )
    return [recommendation_path, transcript_path]


async def main_async() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--student-id", default="s001")
    parser.add_argument("--question", required=True)
    parser.add_argument(
        "--live",
        action="store_true",
        help="Use OpenAI Agents SDK live model path.",
    )
    parser.add_argument("--output-dir", default=None)
    args = parser.parse_args()

    run_id = datetime.now(UTC).strftime("%Y%m%dT%H%M%SZ")
    output_dir = Path(args.output_dir or f"artifacts/runs/{run_id}")
    set_tool_log_path(output_dir / "tool_call_log.jsonl")
    mode = "live-sdk" if args.live else "offline-deterministic"
    try:
        recommendation = (
            await run_live_agent(args.question, args.student_id)
            if args.live
            else advise_offline(args.question, args.student_id)
        )
    except InputGuardrailTripwireTriggered:
        decision = evaluate_out_of_scope_advising(args.question)
        recommendation = advise_offline(decision.reason, args.student_id)
    payload = recommendation.model_dump_json(indent=2)
    write_run_artifacts(payload, args.question, mode, output_dir)
    print(json.dumps(json.loads(payload), indent=2))


def main() -> None:
    asyncio.run(main_async())


if __name__ == "__main__":
    main()
