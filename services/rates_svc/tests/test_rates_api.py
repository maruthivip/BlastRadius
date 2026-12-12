from fastapi.testclient import TestClient

from rates_svc import api


def test_get_lane_served_from_cache(monkeypatch):
    rate = {"lane_id": "CNSHA-NLRTM", "base_rate_per_kg": "2.1000", "fuel_pct": "14.00", "currency": "USD"}
    monkeypatch.setattr(api, "get_cached_rate", lambda lane_id: rate)
    response = TestClient(api.app).get("/v1/rates/lanes/CNSHA-NLRTM")
    assert response.status_code == 200
    assert response.json()["fuel_pct"] == "14.00"
