import os

RATES_DB_URL = os.environ.get("RATES_DB_URL", "sqlite:///rates.db")
FUEL_INDEX_URL = os.environ.get("FUEL_INDEX_URL", "https://fuel-index.example.net")
KAFKA_BOOTSTRAP = os.environ.get("KAFKA_BOOTSTRAP", "localhost:9092")
RATES_REDIS_URL = os.environ.get("RATES_REDIS_URL", "redis://localhost:6379/0")
