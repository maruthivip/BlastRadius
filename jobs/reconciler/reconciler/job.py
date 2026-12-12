import os
from dataclasses import dataclass

from sqlalchemy import create_engine, text

RECON_DB_URL = os.environ.get("RECON_DB_URL", "sqlite:///finance_replica.db")
# Strict mode also flags invoices whose amount differs by a single minor unit.
RECON_STRICT_MODE = os.environ.get("RECON_STRICT_MODE", "false") == "true"

MISMATCH_SQL = text(
    """
    SELECT b.id AS booking_id, b.total_minor, b.currency, i.amount_minor
    FROM booking b
    LEFT JOIN invoice i ON i.booking_id = b.id
    WHERE b.status = 'CONFIRMED'
    """
)


@dataclass
class Mismatch:
    booking_id: str
    booked_minor: int
    invoiced_minor: int | None


def find_mismatches() -> list[Mismatch]:
    tolerance = 0 if RECON_STRICT_MODE else 1
    engine = create_engine(RECON_DB_URL)
    with engine.connect() as conn:
        rows = conn.execute(MISMATCH_SQL).all()
    return [
        Mismatch(r.booking_id, r.total_minor, r.amount_minor)
        for r in rows
        if r.amount_minor is None or abs(r.total_minor - r.amount_minor) > tolerance
    ]


if __name__ == "__main__":
    for mismatch in find_mismatches():
        print(mismatch)
