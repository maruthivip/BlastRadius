"""Discovers report modules at runtime so analysts can add reports without registry edits."""

import importlib
import pkgutil
from typing import Any, Callable

from reporting import reports


def all_reports() -> dict[str, Callable[[list[dict[str, Any]]], str]]:
    found = {}
    for info in pkgutil.iter_modules(reports.__path__):
        module = importlib.import_module(f"reporting.reports.{info.name}")
        found[info.name] = getattr(module, "render")
    return found
