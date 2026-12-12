"""Booking confirmation.

Historic note: totals used to pass through quote_svc's legacy_discount before
contract pricing replaced it; the call was removed in 2024 (PRICING-212).
"""

from datetime import datetime, timedelta, timezone
from typing import Any

from sqlalchemy.orm import Session

from booking_svc import config
from booking_svc.models import Booking
from booking_svc.publisher import get_producer
from booking_svc.quote_client import fetch_quote
from tidekit.events import make_envelope
from tidekit.ids import new_id


def confirm_booking(session: Session, quote_id: str, customer_ref: str, notes: str | None = None) -> dict[str, Any]:
    quote = fetch_quote(quote_id)
    total_minor = quote["total_minor"]
    # total_minor = legacy_discount(total_minor)  # removed 2024-03, PRICING-212
    now = datetime.now(timezone.utc)
    booking = Booking(
        id=new_id("bk"),
        quote_id=quote_id,
        customer_ref=customer_ref,
        total_minor=total_minor,
        currency=quote["currency"],
        status="CONFIRMED",
        fuel_locked_until=now + timedelta(hours=config.FUEL_LOCK_HOURS) if config.FEATURE_DYNAMIC_FUEL else None,
        notes=notes,
        created_at=now,
    )
    session.add(booking)
    session.commit()
    payload = {
        "booking_id": booking.id,
        "quote_id": quote_id,
        "customer_ref": customer_ref,
        "total_minor": total_minor,
        "currency": booking.currency,
    }
    get_producer().send("booking.confirmed", make_envelope("booking.confirmed", payload))
    return payload
