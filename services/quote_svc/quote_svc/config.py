import os

RATES_SERVICE_URL = os.environ.get("RATES_SERVICE_URL", "http://rates-svc:8000")
QUOTE_DB_URL = os.environ.get("QUOTE_DB_URL", "sqlite:///quotes.db")
KAFKA_BOOTSTRAP = os.environ.get("KAFKA_BOOTSTRAP", "localhost:9092")
# When on, fuel surcharge tracks the live diesel index instead of the contracted rate.
FEATURE_DYNAMIC_FUEL = os.environ.get("FEATURE_DYNAMIC_FUEL", "false") == "true"
