"""Prefixed, sortable-enough identifiers for Tidewater entities."""

import uuid


def new_id(prefix: str) -> str:
    """Return an id such as 'bk_4f1c...'; the prefix names the entity type."""
    return f"{prefix}_{uuid.uuid4().hex}"
