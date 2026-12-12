from tidekit.events import make_envelope
from tracking_svc import consumer


def test_booking_confirmed_opens_shipment_with_eta():
    consumer.handle_message(make_envelope("booking.confirmed", {
        "booking_id": "bk_1", "origin_port": "CNSHA", "dest_port": "NLRTM"}))
    assert consumer.OPENED[-1].booking_id == "bk_1"
    assert consumer.OPENED[-1].eta is not None
