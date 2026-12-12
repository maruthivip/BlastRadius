import os

KAFKA_BOOTSTRAP = os.environ.get("KAFKA_BOOTSTRAP", "localhost:9092")
SMTP_HOST = os.environ.get("NOTIFY_SMTP_HOST", "localhost")
SENDER = os.environ.get("NOTIFY_SENDER", "billing@tidewater.example")
