from __future__ import annotations

from datetime import date

from app.models.domain import City, LanguageCode, PanchangCacheEntry, PanchangRecord
from app.models.responses import PanchangResponse
from app.providers.panchang_provider import PanchangProvider
from app.repositories.city import CityRepository
from app.repositories.panchang_cache import PanchangCacheRepository
from app.services.localization import LocalizationService


class CityNotFoundError(ValueError):
    """Raised when a requested city is not configured."""


class PanchangService:
    def __init__(
        self,
        city_repository: CityRepository,
        cache_repository: PanchangCacheRepository,
        provider: PanchangProvider,
        localization_service: LocalizationService,
        cache_ttl_seconds: int = 21600,
    ) -> None:
        self.city_repository = city_repository
        self.cache_repository = cache_repository
        self.provider = provider
        self.localization_service = localization_service
        self.cache_ttl_seconds = cache_ttl_seconds

    def search_cities(self, query: str, limit: int = 10) -> list[City]:
        return self.city_repository.search(query=query, limit=limit)

    def get_panchang(
        self,
        city_id: str,
        language: LanguageCode,
        for_date: date | None = None,
    ) -> PanchangResponse:
        city = self.city_repository.get(city_id)
        if city is None or not city.is_active:
            raise CityNotFoundError(f"City '{city_id}' is not available.")

        target_date = for_date or date.today()
        cached = self.cache_repository.get(city_id=city_id, for_date=target_date, language=language)
        if cached is not None:
            return self._to_response(city=city, entry=cached, cache_hit=True)

        record = self.provider.fetch(city=city, for_date=target_date, language=language)
        entry = self._to_cache_entry(city=city, record=record)
        self.cache_repository.set(entry)
        return self._to_response(city=city, entry=entry, cache_hit=False)

    def _to_cache_entry(self, city: City, record: PanchangRecord) -> PanchangCacheEntry:
        entry = PanchangCacheEntry(
            cache_key=f"{record.city_id}:{record.language}:{record.date.isoformat()}",
            city_id=record.city_id,
            language=record.language,
            date=record.date,
            provider_response_json=record.model_dump(mode="json"),
            tithi=record.tithi,
            nakshatra=record.nakshatra,
            yoga=record.yoga,
            karana=record.karana,
            sunrise=record.sunrise,
            sunset=record.sunset,
            festivals=record.festivals,
            localized_summary="",
            provider_name=record.provider_name,
            fetched_at=record.generated_at,
            ttl_seconds=self.cache_ttl_seconds,
        )
        entry.localized_summary = self.localization_service.format_panchang_summary(city=city, entry=entry)
        return entry

    def _to_response(self, city: City, entry: PanchangCacheEntry, cache_hit: bool) -> PanchangResponse:
        return PanchangResponse(
            city=city,
            language=entry.language,
            date=entry.date,
            tithi=entry.tithi,
            nakshatra=entry.nakshatra,
            yoga=entry.yoga,
            karana=entry.karana,
            sunrise=entry.sunrise,
            sunset=entry.sunset,
            festivals=entry.festivals,
            provider_name=entry.provider_name,
            generated_at=entry.fetched_at,
            summary_text=entry.localized_summary,
            cache_hit=cache_hit,
        )
