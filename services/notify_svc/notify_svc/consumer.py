import smtplib
from email.message import EmailMessage

from kafka import KafkaConsumer

from notify_svc.config import KAFKA_BOOTSTRAP, SENDER, SMTP_HOST
from notify_svc.templates import render_invoice_email
from tidekit.events import parse_envelope


def send_email(recipient: str, body: str) -> None:
    message = EmailMessage()
    message["From"], message["To"], message["Subject"] = SENDER, recipient, "Your Tidewater invoice"
    message.set_content(body)
    with smtplib.SMTP(SMTP_HOST) as smtp:
        smtp.send_message(message)


def handle_message(raw: bytes) -> str:
    envelope = parse_envelope(raw)
    body = render_invoice_email(envelope.payload)
    send_email(envelope.payload.get("customer_email", "accounts@customer.example"), body)
    return body


def run() -> None:
    consumer = KafkaConsumer("invoice.issued", bootstrap_servers=KAFKA_BOOTSTRAP, group_id="notify_svc")
    for message in consumer:
        handle_message(message.value)
