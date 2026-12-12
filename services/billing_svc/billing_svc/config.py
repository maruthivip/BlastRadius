import os

BILLING_DB_URL = os.environ.get("BILLING_DB_URL", "sqlite:///billing.db")
KAFKA_BOOTSTRAP = os.environ.get("KAFKA_BOOTSTRAP", "localhost:9092")
DEFAULT_TAX_RATE = os.environ.get("BILLING_DEFAULT_TAX_RATE", "0.00")
