from kafka import KafkaProducer

from rates_svc.config import KAFKA_BOOTSTRAP
from tidekit.events import make_envelope

_producer: KafkaProducer | None = None


def get_producer() -> KafkaProducer:
    global _producer
    if _producer is None:
        _producer = KafkaProducer(bootstrap_servers=KAFKA_BOOTSTRAP)
    return _producer


def publish_rate_change(lane_id: str, fuel_pct: float) -> None:
    """Tell downstream pricing caches that a lane's rate changed."""
    get_producer().send("rates.updated", make_envelope("rates.updated", {"lane_id": lane_id, "fuel_pct": fuel_pct}))
