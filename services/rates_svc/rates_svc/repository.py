from datetime import datetime, timezone
from decimal import Decimal

from sqlalchemy.orm import Session

from rates_svc.models import LaneRate


def get_lane_rate_row(session: Session, lane_id: str) -> LaneRate | None:
    return session.get(LaneRate, lane_id)


def upsert_lane_rate(session: Session, lane_id: str, base_rate_per_kg: Decimal, fuel_pct: Decimal) -> LaneRate:
    row = session.get(LaneRate, lane_id)
    if row is None:
        origin, dest = lane_id.split("-")
        row = LaneRate(lane_id=lane_id, origin_port=origin, dest_port=dest, currency="USD")
        session.add(row)
    row.base_rate_per_kg = base_rate_per_kg
    row.fuel_pct = fuel_pct
    row.valid_from = datetime.now(timezone.utc)
    session.commit()
    return row
