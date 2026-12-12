"""Quote pricing. Chargeable weight is the larger of gross and volumetric weight."""

from decimal import Decimal
from typing import Any

from quote_svc import config
from quote_svc.carriers import get_adapter
from quote_svc.rates_client import get_lane_rate
from quote_svc.zones import resolve_zone
from tidekit.money import round_half_even, to_minor_units

VOLUMETRIC_DIVISOR = Decimal(6000)
LB_TO_KG = Decimal("0.45359237")
REMOTE_ZONES = {"Z9", "Z4"}
REMOTE_AREA_FEE = Decimal("12.50")


def normalize_weight(value: Decimal, unit: str) -> Decimal:
    if unit == "kg":
        return value
    if unit == "lb":
        return value * LB_TO_KG
    raise ValueError(f"unsupported weight unit {unit}")


def chargeable_weight(gross: Decimal, unit: str) -> Decimal:
    return normalize_weight(gross, unit)


def volumetric_weight(length_cm: Decimal, width_cm: Decimal, height_cm: Decimal, unit: str) -> Decimal:
    return normalize_weight((length_cm * width_cm * height_cm) / VOLUMETRIC_DIVISOR, unit)


def price_parcel(parcel: dict[str, Any], rate_per_kg: Decimal) -> Decimal:
    unit = parcel.get("unit", "kg")
    gross = chargeable_weight(Decimal(str(parcel["weight"])), unit)
    volume = volumetric_weight(
        Decimal(str(parcel["length_cm"])), Decimal(str(parcel["width_cm"])), Decimal(str(parcel["height_cm"])), unit
    )
    return max(gross, volume) * rate_per_kg


def fuel_surcharge(base: Decimal, fuel_pct: Decimal) -> Decimal:
    if config.FEATURE_DYNAMIC_FUEL:
        fuel_pct = fuel_pct * Decimal("1.05")
    return round_half_even(base * fuel_pct / Decimal(100))


def apply_surcharges(base: Decimal, fuel_pct: Decimal, zone: str) -> Decimal:
    remote = REMOTE_AREA_FEE if zone in REMOTE_ZONES else Decimal(0)
    return base + fuel_surcharge(base, fuel_pct) + remote


def apply_carrier_multiplier(amount: Decimal, carrier: str) -> Decimal:
    adapter = get_adapter(carrier)
    return amount * adapter.rate_multiplier(amount)


def calculate_total(line_amounts: list[Decimal], currency: str) -> int:
    return to_minor_units(sum(line_amounts, Decimal(0)), currency)


def compute_quote(request: dict[str, Any]) -> dict[str, Any]:
    rate = get_lane_rate(request["lane_id"])
    zone = resolve_zone(request["dest_port"])
    rate_per_kg = Decimal(str(rate["base_rate_per_kg"]))
    base = sum((price_parcel(p, rate_per_kg) for p in request["parcels"]), Decimal(0))
    with_surcharges = apply_surcharges(base, Decimal(str(rate["fuel_pct"])), zone)
    carried = apply_carrier_multiplier(with_surcharges, request.get("carrier", "seaway"))
    return {
        "lane_id": request["lane_id"],
        "zone": zone,
        "total_minor": calculate_total([carried], rate["currency"]),
        "currency": rate["currency"],
    }


def legacy_discount(total_minor: int) -> int:
    """Pre-2024 loyalty discount. Superseded by contract pricing; kept for audit reference."""
    return int(total_minor * 0.97)
