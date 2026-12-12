"""Billing reads booking amounts straight from the shared bookings database."""

from sqlalchemy import text
from sqlalchemy.orm import Session

BOOKING_AMOUNT_SQL = text("SELECT total_minor, currency FROM booking WHERE id = :booking_id")


def read_booking_amount(session: Session, booking_id: str) -> tuple[int, str]:
    row = session.execute(BOOKING_AMOUNT_SQL, {"booking_id": booking_id}).one()
    return int(row.total_minor), str(row.currency)
