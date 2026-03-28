from __future__ import annotations

from datetime import time

from app.data.translations import TRANSLATIONS
from app.models.domain import City, LanguageCode, PanchangCacheEntry


class LocalizationService:
    def __init__(self, translations: dict[str, dict[str, str]] | None = None) -> None:
        self.translations = translations or TRANSLATIONS

    def text(self, key: str, language: LanguageCode, **kwargs: str) -> str:
        template = self.translations[language][key]
        return template.format(**kwargs)

    def follow_up_suggestions(self, language: LanguageCode) -> list[str]:
        return [
            self.text("follow_up_sources", language),
            self.text("follow_up_more", language),
            self.text("follow_up_today", language),
            self.text("follow_up_reminder", language),
        ]

    def refusal_text(self, reason: str, language: LanguageCode) -> str:
        if reason == "restricted_query":
            return self.text("restricted_refusal", language)
        return self.text("insufficient_sources_refusal", language)

    def format_panchang_summary(self, city: City, entry: PanchangCacheEntry) -> str:
        city_name = self.city_name(city=city, language=entry.language)
        summary = self.text(
            "panchang_summary",
            entry.language,
            city=city_name,
            tithi=entry.tithi,
            nakshatra=entry.nakshatra,
            sunrise=self.format_time(entry.sunrise),
            sunset=self.format_time(entry.sunset),
        )
        return f"{summary} {self.text('panchang_follow_up', entry.language)}"

    def reminder_confirmation(self, city: City, local_send_time: time, language: LanguageCode) -> str:
        return self.text(
            "reminder_confirmation",
            language,
            city=self.city_name(city=city, language=language),
            time=self.format_time(local_send_time),
        )

    def reminder_cancelled(self, language: LanguageCode) -> str:
        return self.text("reminder_cancelled", language)

    def reminder_digest(self, city: City, entry: PanchangCacheEntry) -> str:
        festival_clause_key = "festival_clause" if entry.festivals else "no_festival_clause"
        festival_clause = self.text(
            festival_clause_key,
            entry.language,
            festival=entry.festivals[0] if entry.festivals else "",
        )
        return self.text(
            "reminder_digest",
            entry.language,
            city=self.city_name(city=city, language=entry.language),
            weekday=entry.date.strftime("%A"),
            tithi=entry.tithi,
            nakshatra=entry.nakshatra,
            sunrise=self.format_time(entry.sunrise),
            sunset=self.format_time(entry.sunset),
            festival_clause=festival_clause,
        )

    def city_missing(self, language: LanguageCode) -> str:
        return self.text("whatsapp_city_missing", language)

    def city_name(self, city: City, language: LanguageCode) -> str:
        if language == "en":
            return city.name_en
        return city.name_local

    def format_time(self, value: time) -> str:
        return value.strftime("%I:%M %p").lstrip("0")
