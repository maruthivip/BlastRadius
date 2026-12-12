"""Great-circle distance between known ports."""

import math

PORT_COORDS = {
    "CNSHA": (31.23, 121.47),
    "SGSIN": (1.26, 103.84),
    "NLRTM": (51.95, 4.14),
    "DEHAM": (53.55, 9.99),
    "USLAX": (33.74, -118.27),
    "USNYC": (40.68, -74.04),
    "INNSA": (18.95, 72.95),
    "LKCMB": (6.95, 79.85),
}


def haversine_km(origin_port: str, dest_port: str) -> float:
    """Distance in kilometres between two ports in PORT_COORDS."""
    lat1, lon1 = PORT_COORDS[origin_port]
    lat2, lon2 = PORT_COORDS[dest_port]
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp, dl = math.radians(lat2 - lat1), math.radians(lon2 - lon1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 6371.0 * 2 * math.asin(math.sqrt(a))
