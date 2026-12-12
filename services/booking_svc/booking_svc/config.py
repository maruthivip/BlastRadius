import os

QUOTE_SERVICE_URL = os.environ.get("QUOTE_SERVICE_URL", "http://quote-svc:8000")
BOOKING_DB_URL = os.environ.get("BOOKING_DB_URL", "sqlite:///bookings.db")
KAFKA_BOOTSTRAP = os.environ.get("KAFKA_BOOTSTRAP", "localhost:9092")
# Shared with quote_svc: with dynamic fuel on, a booking locks its quoted fuel for 72 hours.
FEATURE_DYNAMIC_FUEL = os.environ.get("FEATURE_DYNAMIC_FUEL", "false") == "true"
FUEL_LOCK_HOURS = 72
