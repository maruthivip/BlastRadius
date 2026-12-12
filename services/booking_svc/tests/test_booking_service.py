from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from booking_svc import service
from booking_svc.models import Base, Booking
from tidekit.testing.fixtures import make_booking_dict


class FakeProducer:
    def __init__(self):
        self.sent = []

    def send(self, topic, value):
        self.sent.append((topic, value))


def test_confirm_booking_persists_and_publishes(monkeypatch):
    engine = create_engine("sqlite://")
    Base.metadata.create_all(engine)
    session = sessionmaker(bind=engine)()
    expected = make_booking_dict()
    producer = FakeProducer()
    monkeypatch.setattr(service, "fetch_quote", lambda quote_id: {
        "total_minor": expected["total_minor"], "currency": expected["currency"]})
    monkeypatch.setattr(service, "get_producer", lambda: producer)
    payload = service.confirm_booking(session, expected["quote_id"], expected["customer_ref"])
    assert session.get(Booking, payload["booking_id"]).total_minor == expected["total_minor"]
    assert producer.sent[0][0] == "booking.confirmed"
