from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol

from app.models.domain import City


class CityRepository(Protocol):
    def get(self, city_id: str) -> City | None:
        """Fetch one city by its canonical identifier."""

    def search(self, query: str, limit: int = 10) -> list[City]:
        """Search cities by English name, local name, or state."""


@dataclass(slots=True)
class InMemoryCityRepository:
    cities: list[City]

    def get(self, city_id: str) -> City | None:
        for city in self.cities:
            if city.city_id == city_id:
                return city
        return None

    def search(self, query: str, limit: int = 10) -> list[City]:
        lowered_query = query.casefold().strip()
        if not lowered_query:
            return []

        def score(city: City) -> tuple[int, str]:
            candidates = [city.name_en, city.name_local, city.state]
            exact_prefix = any(candidate.casefold().startswith(lowered_query) for candidate in candidates)
            contains = any(lowered_query in candidate.casefold() for candidate in candidates)
            if exact_prefix:
                return (0, city.name_en)
            if contains:
                return (1, city.name_en)
            return (2, city.name_en)

        matches = [city for city in self.cities if score(city)[0] < 2]
        matches.sort(key=score)
        return matches[:limit]
