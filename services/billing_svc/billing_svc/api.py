from typing import Any

from fastapi import APIRouter, FastAPI, HTTPException

from billing_svc.db import get_session
from billing_svc.models import Invoice

router = APIRouter()


@router.get("/v1/invoices/{invoice_id}")
def get_invoice(invoice_id: str) -> dict[str, Any]:
    row = get_session().get(Invoice, invoice_id)
    if row is None:
        raise HTTPException(status_code=404, detail="unknown invoice")
    return {"invoice_id": row.id, "booking_id": row.booking_id, "amount_minor": row.amount_minor,
            "currency": row.currency, "status": row.status}


app = FastAPI(title="billing_svc")
app.include_router(router)
