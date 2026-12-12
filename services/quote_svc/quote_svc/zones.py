"""Zone resolution. Sub-zones (suffix A) roll up to their parent zone; some parents
are transshipment hubs expressed as ports, which are resolved again."""

from tidekit_geo.zones import zone_for_port

ZONE_PARENTS: dict[str, str | None] = {
    "Z4A": "P:LKCMB",
    "Z1": None,
    "Z2": None,
    "Z3": None,
    "Z4": None,
    "Z9": None,
}

MAX_ZONE_DEPTH = 3


def resolve_zone(port_code: str, depth: int = 0) -> str:
    zone = zone_for_port(port_code)
    if zone.endswith("A") and depth < MAX_ZONE_DEPTH:
        return resolve_parent_zone(zone, depth + 1)
    return zone


def resolve_parent_zone(zone: str, depth: int = 0) -> str:
    parent = ZONE_PARENTS.get(zone)
    if parent is None:
        return zone
    if parent.startswith("P:"):
        return resolve_zone(parent[2:], depth + 1)
    return parent
