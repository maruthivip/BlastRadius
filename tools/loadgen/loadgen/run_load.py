import os
import random

import httpx
import requests

RATES_URL = os.environ.get("LOADGEN_RATES_URL", "http://rates-svc:8000")
BOOKING_URL = os.environ.get("LOADGEN_BOOKING_URL", "http://booking-svc:8000")
LANES = ["CNSHA-NLRTM", "SGSIN-USLAX", "INNSA-DEHAM"]


def warm_rate_cache() -> None:
    for lane_id in LANES:
        httpx.get(f"{RATES_URL}/v1/rates/lanes/{lane_id}", timeout=5.0)


def book_random(quote_ids: list[str]) -> int:
    response = requests.post(
        f"{BOOKING_URL}/v1/bookings",
        json={"quote_id": random.choice(quote_ids), "customer_ref": "LOADGEN"},
        timeout=10,
    )
    return response.status_code


if __name__ == "__main__":
    warm_rate_cache()
    print(book_random(["qt_seed_1", "qt_seed_2"]))
