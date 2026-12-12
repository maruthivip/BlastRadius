"""Port to pricing-zone mapping. The table can be overridden per environment."""

import json
from pathlib import Path

from tidekit.config import env

_BUILTIN_ZONES = {
    "CNSHA": "Z1",
    "SGSIN": "Z1",
    "NLRTM": "Z2",
    "DEHAM": "Z2",
    "USLAX": "Z3",
    "USNYC": "Z3",
    "INNSA": "Z4A",
    "LKCMB": "Z4",
}


def load_zone_table() -> dict[str, str]:
    """Return the port -> zone table, from TIDEWATER_ZONE_TABLE when it is set."""
    path = env("TIDEWATER_ZONE_TABLE", "")
    if path and Path(path).exists():
        return dict(json.loads(Path(path).read_text()))
    return dict(_BUILTIN_ZONES)


def zone_for_port(port_code: str) -> str:
    """Pricing zone of a UN/LOCODE port; unknown ports fall into the remote zone Z9."""
    return load_zone_table().get(port_code, "Z9")
