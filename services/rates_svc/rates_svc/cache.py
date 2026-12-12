"""Read-through Redis cache in front of lane_rate."""

import json
from typing import Any

import redis

from rates_svc.config import RATES_REDIS_URL

_client: redis.Redis | None = None


def _redis() -> redis.Redis:
    global _client
    if _client is None:
        _client = redis.Redis.from_url(RATES_REDIS_URL)
    return _client


def get_cached_rate(lane_id: str) -> dict[str, Any] | None:
    raw = _redis().get(f"lane_rate:{lane_id}")
    return json.loads(raw) if raw else None


def set_cached_rate(lane_id: str, rate: dict[str, Any]) -> None:
    _redis().setex(f"lane_rate:{lane_id}", 300, json.dumps(rate))
