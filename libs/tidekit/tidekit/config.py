"""Typed access to environment configuration."""

import os


def env(name: str, default: str | None = None) -> str:
    """Read a required setting; fall back to default, else fail loudly."""
    value = os.environ.get(name, default)
    if value is None:
        raise RuntimeError(f"missing required setting {name}")
    return value
