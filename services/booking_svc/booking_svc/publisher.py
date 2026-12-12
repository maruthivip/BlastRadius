from kafka import KafkaProducer

from booking_svc.config import KAFKA_BOOTSTRAP

_producer: KafkaProducer | None = None


def get_producer() -> KafkaProducer:
    global _producer
    if _producer is None:
        _producer = KafkaProducer(bootstrap_servers=KAFKA_BOOTSTRAP)
    return _producer
