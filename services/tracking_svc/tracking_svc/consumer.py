"""Shipment scan events come from the HarborScan handheld app, which lives in a
separate repository and is not part of this estate."""

from datetime import datetime

from kafka import KafkaConsumer

from tidekit.events import parse_envelope
from tidekit.ids import new_id
from tracking_svc.config import KAFKA_BOOTSTRAP
from tracking_svc.eta import estimate_eta
from tracking_svc.models import Shipment, ShipmentEvent

OPENED: list[Shipment] = []
SCANS: list[ShipmentEvent] = []


def open_shipment(payload: dict) -> Shipment:
    shipment = Shipment(
        id=new_id("shp"),
        booking_id=payload["booking_id"],
        status="OPEN",
        eta=estimate_eta(payload.get("origin_port", "CNSHA"), payload.get("dest_port", "NLRTM")),
    )
    OPENED.append(shipment)
    return shipment


def record_scan(payload: dict) -> ShipmentEvent:
    event = ShipmentEvent(
        id=new_id("sev"),
        shipment_id=payload["shipment_id"],
        location=payload["location"],
        scanned_at=datetime.fromisoformat(payload["scanned_at"]),
    )
    SCANS.append(event)
    return event


def handle_message(raw: bytes) -> None:
    envelope = parse_envelope(raw)
    if envelope.topic == "booking.confirmed":
        open_shipment(envelope.payload)
    elif envelope.topic == "shipment.scanned":
        record_scan(envelope.payload)


def run() -> None:
    consumer = KafkaConsumer(bootstrap_servers=KAFKA_BOOTSTRAP, group_id="tracking_svc")
    consumer.subscribe(["booking.confirmed", "shipment.scanned"])
    for message in consumer:
        handle_message(message.value)
