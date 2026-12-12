"""Keeps the quote cache honest when rates_svc changes a lane."""

from kafka import KafkaConsumer

from quote_svc.config import KAFKA_BOOTSTRAP
from quote_svc.repository import get_repository
from tidekit.events import parse_envelope


def handle_message(raw: bytes) -> None:
    envelope = parse_envelope(raw)
    get_repository().invalidate_lane(envelope.payload["lane_id"])


def run() -> None:
    consumer = KafkaConsumer("rates.updated", bootstrap_servers=KAFKA_BOOTSTRAP, group_id="quote_svc")
    for message in consumer:
        handle_message(message.value)
