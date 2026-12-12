"""Envelope format for every Kafka message published inside the estate."""

import json
from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any

from tidekit.ids import new_id


@dataclass(frozen=True)
class EventEnvelope:
    topic: str
    event_id: str
    occurred_at: str
    payload: dict[str, Any]


def make_envelope(topic: str, payload: dict[str, Any]) -> bytes:
    """Wrap a payload in the standard envelope and serialise it for Kafka."""
    envelope = {
        "topic": topic,
        "event_id": new_id("evt"),
        "occurred_at": datetime.now(timezone.utc).isoformat(),
        "payload": payload,
    }
    return json.dumps(envelope).encode("utf-8")


def parse_envelope(raw: bytes) -> EventEnvelope:
    """Decode a Kafka message value produced by make_envelope."""
    data = json.loads(raw.decode("utf-8"))
    return EventEnvelope(
        topic=data["topic"],
        event_id=data["event_id"],
        occurred_at=data["occurred_at"],
        payload=data["payload"],
    )
