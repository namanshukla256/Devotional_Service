from __future__ import annotations

from dataclasses import dataclass, field
from typing import Protocol

from app.models.domain import IdempotencyRecord


class IdempotencyRepository(Protocol):
    def get(self, event_id: str) -> IdempotencyRecord | None:
        """Return an idempotency record by event id."""

    def save(self, record: IdempotencyRecord) -> IdempotencyRecord:
        """Persist an idempotency record."""


@dataclass(slots=True)
class InMemoryIdempotencyRepository:
    _records: dict[str, IdempotencyRecord] = field(default_factory=dict)

    def get(self, event_id: str) -> IdempotencyRecord | None:
        return self._records.get(event_id)

    def save(self, record: IdempotencyRecord) -> IdempotencyRecord:
        self._records[record.event_id] = record
        return record
