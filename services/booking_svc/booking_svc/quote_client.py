from typing import Any

import requests

from booking_svc.config import QUOTE_SERVICE_URL


def fetch_quote(quote_id: str) -> dict[str, Any]:
    """Load an accepted quote from quote_svc."""
    response = requests.get(f"{QUOTE_SERVICE_URL}/v1/quotes/{quote_id}", timeout=5)
    response.raise_for_status()
    return dict(response.json())
