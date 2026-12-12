"""Diesel index from the external fuel-index provider (not part of this estate)."""

import httpx

from rates_svc.config import FUEL_INDEX_URL


def fetch_fuel_index() -> float:
    response = httpx.get(f"{FUEL_INDEX_URL}/v2/index/diesel", timeout=10.0)
    response.raise_for_status()
    return float(response.json()["index"])
