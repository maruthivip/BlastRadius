from billing_svc import consumer
from tidekit.events import make_envelope
from tidekit.testing.fixtures import make_booking_dict


def test_booking_confirmed_message_issues_invoice(monkeypatch):
    issued = []
    monkeypatch.setattr(consumer, "get_session", lambda: "session")
    monkeypatch.setattr(consumer, "issue_invoice", lambda session, booking_id: issued.append(booking_id))
    booking = make_booking_dict(booking_id="bk_42")
    consumer.handle_message(make_envelope("booking.confirmed", booking))
    assert issued == ["bk_42"]
