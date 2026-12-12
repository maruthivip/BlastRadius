from datetime import datetime, timedelta, timezone

from tidekit_geo.distance import haversine_km
from tracking_svc.config import VESSEL_SPEED_KMH


def estimate_eta(origin_port: str, dest_port: str) -> datetime:
    hours = haversine_km(origin_port, dest_port) / VESSEL_SPEED_KMH
    return datetime.now(timezone.utc) + timedelta(hours=hours)
