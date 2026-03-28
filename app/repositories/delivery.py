from __future__ import annotations

from dataclasses import dataclass, field
from typing import Protocol

from app.models.domain import OutboundDelivery


class DeliveryRepository(Protocol):
    def get_by_dedupe_key(self, dedupe_key: str) -> OutboundDelivery | None:
        """Return a delivery if it has already been attempted."""

    def save(self, delivery: OutboundDelivery) -> OutboundDelivery:
        """Persist a delivery attempt."""

    def list_failures(self) -> list[OutboundDelivery]:
        """Return failed outbound deliveries."""


@dataclass(slots=True)
class InMemoryDeliveryRepository:
    _deliveries: dict[str, OutboundDelivery] = field(default_factory=dict)

    def get_by_dedupe_key(self, dedupe_key: str) -> OutboundDelivery | None:
        return self._deliveries.get(dedupe_key)

    def save(self, delivery: OutboundDelivery) -> OutboundDelivery:
        self._deliveries[delivery.dedupe_key] = delivery
        return delivery

    def list_failures(self) -> list[OutboundDelivery]:
        return [delivery for delivery in self._deliveries.values() if delivery.status == "failed"]
