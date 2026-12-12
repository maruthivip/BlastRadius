from decimal import Decimal
from typing import Any

from fastapi import APIRouter, FastAPI, HTTPException
from pydantic import BaseModel

from rates_svc.cache import get_cached_rate, set_cached_rate
from rates_svc.db import get_session
from rates_svc.publisher import publish_rate_change
from rates_svc.repository import get_lane_rate_row, upsert_lane_rate

router = APIRouter()


class LaneRateUpdate(BaseModel):
    base_rate_per_kg: Decimal
    fuel_pct: Decimal


@router.get("/v1/rates/lanes/{lane_id}")
def get_lane(lane_id: str) -> dict[str, Any]:
    cached = get_cached_rate(lane_id)
    if cached:
        return cached
    row = get_lane_rate_row(get_session(), lane_id)
    if row is None:
        raise HTTPException(status_code=404, detail="unknown lane")
    rate = {
        "lane_id": row.lane_id,
        "base_rate_per_kg": str(row.base_rate_per_kg),
        "fuel_pct": str(row.fuel_pct),
        "currency": row.currency,
    }
    set_cached_rate(lane_id, rate)
    return rate


@router.put("/v1/rates/lanes/{lane_id}")
def update_lane(lane_id: str, body: LaneRateUpdate) -> dict[str, str]:
    upsert_lane_rate(get_session(), lane_id, body.base_rate_per_kg, body.fuel_pct)
    publish_rate_change(lane_id, float(body.fuel_pct))
    return {"lane_id": lane_id, "status": "updated"}


app = FastAPI(title="rates_svc")
app.include_router(router)
