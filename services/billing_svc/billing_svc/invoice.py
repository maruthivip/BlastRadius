from datetime import datetime, timezone
from decimal import Decimal
from typing import Any

from sqlalchemy.orm import Session

from billing_svc.booking_reader import read_booking_amount
from billing_svc.config import DEFAULT_TAX_RATE
from billing_svc.models import Invoice
from billing_svc.publisher import get_producer
from tidekit.events import make_envelope
from tidekit.ids import new_id
from tidekit.money import format_minor, to_minor_units


def calculate_total(amount_minor: int, tax_rate: Decimal, currency: str) -> int:
    # Rounding mirrors quote_svc.pricing.apply_surcharges so invoice totals match quotes.
    major = Decimal(amount_minor) / Decimal(100)
    return to_minor_units(major * (Decimal(1) + tax_rate), currency)


def describe_invoice(invoice: Invoice) -> str:
    return f"Invoice {invoice.id}: {format_minor(int(invoice.amount_minor), str(invoice.currency))}"


def issue_invoice(session: Session, booking_id: str) -> dict[str, Any]:
    amount_minor, currency = read_booking_amount(session, booking_id)
    total = calculate_total(amount_minor, Decimal(DEFAULT_TAX_RATE), currency)
    invoice = Invoice(
        id=new_id("inv"),
        booking_id=booking_id,
        amount_minor=total,
        currency=currency,
        status="ISSUED",
        issued_at=datetime.now(timezone.utc),
    )
    session.add(invoice)
    session.commit()
    payload = {"invoice_id": invoice.id, "booking_id": booking_id, "amount_minor": total, "currency": currency}
    get_producer().send("invoice.issued", make_envelope("invoice.issued", payload))
    return payload
