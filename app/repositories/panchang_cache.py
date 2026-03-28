from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date
from typing import Protocol

from app.models.domain import LanguageCode, PanchangCacheEntry


class PanchangCacheRepository(Protocol):
    def get(self, city_id: str, for_date: date, language: LanguageCode) -> PanchangCacheEntry | None:
        """Return a cached panchang record if present."""

    def set(self, entry: PanchangCacheEntry) -> PanchangCacheEntry:
        """Store a panchang record and return it."""


@dataclass(slots=True)
class InMemoryPanchangCacheRepository:
    _items: dict[tuple[str, date, LanguageCode], PanchangCacheEntry] = field(default_factory=dict)

    def get(self, city_id: str, for_date: date, language: LanguageCode) -> PanchangCacheEntry | None:
        return self._items.get((city_id, for_date, language))

    def set(self, entry: PanchangCacheEntry) -> PanchangCacheEntry:
        self._items[(entry.city_id, entry.date, entry.language)] = entry
        return entry
