from typing import Any

from fastapi import APIRouter, FastAPI, HTTPException
from pydantic import BaseModel

from quote_svc.pricing import compute_quote
from quote_svc.repository import get_repository

router = APIRouter()


class Parcel(BaseModel):
    weight: float
    unit: str = "kg"
    length_cm: float
    width_cm: float
    height_cm: float


class QuoteRequest(BaseModel):
    lane_id: str
    dest_port: str
    carrier: str = "seaway"
    parcels: list[Parcel]


@router.post("/v1/quotes")
def create_quote(body: QuoteRequest) -> dict[str, Any]:
    quote = compute_quote(body.model_dump())
    quote_id = get_repository().save(quote)
    return {"quote_id": quote_id, **quote}


@router.get("/v1/quotes/{quote_id}")
def get_quote(quote_id: str) -> dict[str, Any]:
    quote = get_repository().get(quote_id)
    if quote is None:
        raise HTTPException(status_code=404, detail="unknown quote")
    return quote


app = FastAPI(title="quote_svc")
app.include_router(router)
