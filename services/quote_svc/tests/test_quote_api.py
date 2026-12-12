from fastapi.testclient import TestClient

from quote_svc import api


class FakeRepository:
    def save(self, quote):
        return "qt_fake"

    def get(self, quote_id):
        return None


def test_create_quote_prices_and_saves(monkeypatch):
    monkeypatch.setattr(api, "compute_quote", lambda request: {
        "lane_id": request["lane_id"], "zone": "Z2", "total_minor": 11000, "currency": "USD"})
    monkeypatch.setattr(api, "get_repository", lambda: FakeRepository())
    response = TestClient(api.app).post("/v1/quotes", json={
        "lane_id": "CNSHA-NLRTM", "dest_port": "NLRTM",
        "parcels": [{"weight": 10, "length_cm": 100, "width_cm": 60, "height_cm": 50}]})
    assert response.status_code == 200
    assert response.json()["quote_id"] == "qt_fake"
