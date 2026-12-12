"""Canonical test payloads shared by service test suites."""

from typing import Any


def make_booking_dict(**overrides: Any) -> dict[str, Any]:
    """A confirmed booking as it appears in the booking.confirmed payload."""
    booking: dict[str, Any] = {
        "booking_id": "bk_test0001",
        "quote_id": "qt_test0001",
        "customer_ref": "CUST-1001",
        "total_minor": 125000,
        "currency": "USD",
        "origin_port": "CNSHA",
        "dest_port": "NLRTM",
    }
    booking.update(overrides)
    return booking
