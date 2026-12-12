from typing import Any

from fastapi import APIRouter, FastAPI, HTTPException
from pydantic import BaseModel

from booking_svc.db import get_session
from booking_svc.models import Booking
from booking_svc.service import confirm_booking

router = APIRouter()


class BookingRequest(BaseModel):
    quote_id: str
    customer_ref: str
    notes: str | None = None


@router.post("/v1/bookings")
def create_booking(body: BookingRequest) -> dict[str, Any]:
    return confirm_booking(get_session(), body.quote_id, body.customer_ref, body.notes)


@router.get("/v1/bookings/{booking_id}")
def get_booking(booking_id: str) -> dict[str, Any]:
    row = get_session().get(Booking, booking_id)
    if row is None:
        raise HTTPException(status_code=404, detail="unknown booking")
    return {"booking_id": row.id, "status": row.status, "total_minor": row.total_minor, "currency": row.currency}


app = FastAPI(title="booking_svc")
app.include_router(router)
