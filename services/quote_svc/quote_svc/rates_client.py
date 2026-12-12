from typing import Any

import httpx

from quote_svc.config import RATES_SERVICE_URL


def get_lane_rate(lane_id: str) -> dict[str, Any]:
    """Fetch the current rate card for a lane from rates_svc."""
    response = httpx.get(f"{RATES_SERVICE_URL}/v1/rates/lanes/{lane_id}", timeout=5.0)
    response.raise_for_status()
    return dict(response.json())
