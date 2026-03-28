from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol

from app.models.domain import ApprovalStatus, ContentSource, LanguageCode


class ContentRepository(Protocol):
    def list_approved(self, language: LanguageCode | None = None) -> list[ContentSource]:
        """Return approved content sources, optionally filtered by language."""


@dataclass(slots=True)
class InMemoryContentRepository:
    sources: list[ContentSource]

    def list_approved(self, language: LanguageCode | None = None) -> list[ContentSource]:
        approved_status: ApprovalStatus = "approved"
        items = [source for source in self.sources if source.approval_status == approved_status]
        if language is None:
            return items
        return [source for source in items if source.language == language]
