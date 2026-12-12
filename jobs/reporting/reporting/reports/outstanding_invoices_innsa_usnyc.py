"""Outstanding invoice value: Nhava Sheva to New York."""

from typing import Any

from tidekit.money import format_minor

LANE = "INNSA-USNYC"


def render(rows: list[dict[str, Any]]) -> str:
    lane_rows = [row for row in rows if row.get("lane_id") == LANE]
    value = sum(row['amount_minor'] for row in lane_rows if row.get('status') != 'PAID')
    return f"Outstanding invoice value {LANE}: {format_minor(value, 'USD')}"
