from decimal import Decimal

from quote_svc import pricing


def test_compute_quote_uses_larger_of_gross_and_volumetric(monkeypatch):
    monkeypatch.setattr(pricing, "get_lane_rate", lambda lane_id: {
        "base_rate_per_kg": "2.00", "fuel_pct": "10.00", "currency": "USD"})
    monkeypatch.setattr(pricing, "resolve_zone", lambda port: "Z2")
    quote = pricing.compute_quote({
        "lane_id": "CNSHA-NLRTM", "dest_port": "NLRTM", "carrier": "seaway",
        "parcels": [{"weight": 10, "length_cm": 100, "width_cm": 60, "height_cm": 50}],
    })
    # volumetric 50 kg beats gross 10 kg: 50 * 2.00 = 100.00, +10% fuel = 110.00
    assert quote["total_minor"] == 11000


def test_normalize_weight_converts_pounds():
    assert pricing.normalize_weight(Decimal("10"), "lb").quantize(Decimal("0.01")) == Decimal("4.54")
