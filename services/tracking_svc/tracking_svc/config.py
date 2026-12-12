import os

TRACKING_DB_URL = os.environ.get("TRACKING_DB_URL", "sqlite:///tracking.db")
KAFKA_BOOTSTRAP = os.environ.get("KAFKA_BOOTSTRAP", "localhost:9092")
VESSEL_SPEED_KMH = float(os.environ.get("TRACKING_VESSEL_SPEED_KMH", "30"))
