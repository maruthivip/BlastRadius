"""Carrier adapters are loaded by name so new carriers ship without code changes here."""

import importlib
from typing import Any

_ADAPTER_MODULES = {
    "seaway": "quote_svc.carriers.seaway",
    "railhaul": "quote_svc.carriers.railhaul",
}


def get_adapter(carrier: str) -> Any:
    module = importlib.import_module(_ADAPTER_MODULES[carrier])
    return getattr(module, "ADAPTER")
