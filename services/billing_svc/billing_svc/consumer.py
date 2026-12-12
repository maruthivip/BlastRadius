from kafka import KafkaConsumer

from billing_svc.config import KAFKA_BOOTSTRAP
from billing_svc.db import get_session
from billing_svc.invoice import issue_invoice
from tidekit.events import parse_envelope


def handle_message(raw: bytes) -> None:
    envelope = parse_envelope(raw)
    issue_invoice(get_session(), envelope.payload["booking_id"])


def run() -> None:
    consumer = KafkaConsumer("booking.confirmed", bootstrap_servers=KAFKA_BOOTSTRAP, group_id="billing_svc")
    for message in consumer:
        handle_message(message.value)
