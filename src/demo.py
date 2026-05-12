"""Safe public demo for the early Jarvis prototype.

This file avoids live microphone capture, cloud speech recognition, OpenAI calls,
Google Cloud calls, ElevenLabs calls, and private local memory databases. It
shows the architecture concept of the original prototype: parse a natural-language
request, convert it into a structured intent, store it in memory, and generate a
confirmation-style response.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass
from datetime import datetime
from pathlib import Path
import json
import re


MEMORY_PATH = Path("memory/jarvis_memory_demo.json")


@dataclass
class ParsedIntent:
    intent: str
    action_type: str
    title: str
    date: str | None
    time: str | None
    details: str
    confirmation_required: bool = True


def parse_command(text: str) -> ParsedIntent:
    """Very small deterministic parser for public demonstration.

    The private prototype used LLM-based parsing. This public demo intentionally
    avoids external API calls while preserving the same structured-action idea.
    """
    lowered = text.lower()
    intent = "schedule" if any(word in lowered for word in ["schedule", "meeting", "calendar"]) else "note"
    action_type = "create_calendar_draft" if intent == "schedule" else "save_note"

    time_match = re.search(r"\b(\d{1,2})(?::(\d{2}))?\s*(am|pm)?\b", lowered)
    time_value = None
    if time_match:
        hour = int(time_match.group(1))
        minute = int(time_match.group(2) or 0)
        meridiem = time_match.group(3)
        if meridiem == "pm" and hour < 12:
            hour += 12
        time_value = f"{hour:02d}:{minute:02d}"

    date_value = datetime.now().strftime("%Y-%m-%d")
    if "tomorrow" in lowered:
        date_value = "DEMO_TOMORROW"

    return ParsedIntent(
        intent=intent,
        action_type=action_type,
        title="Jarvis demo action",
        date=date_value,
        time=time_value,
        details=text,
    )


def save_memory(intent: ParsedIntent, path: Path = MEMORY_PATH) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        records = json.loads(path.read_text(encoding="utf-8"))
    else:
        records = []
    records.append(asdict(intent))
    path.write_text(json.dumps(records, ensure_ascii=False, indent=2), encoding="utf-8")


def confirmation_card(intent: ParsedIntent) -> str:
    payload = asdict(intent)
    return (
        "Jarvis prepared a confirmation card before changing user data.\n"
        f"Action: {payload['action_type']}\n"
        f"Date: {payload['date']}\n"
        f"Time: {payload['time'] or 'not specified'}\n"
        f"Details: {payload['details']}\n"
        "Status: waiting for user confirmation"
    )


def main() -> None:
    command = "Schedule a meeting tomorrow at 3pm to discuss the AI full-stack challenge"
    parsed = parse_command(command)
    save_memory(parsed)
    print(confirmation_card(parsed))


if __name__ == "__main__":
    main()
