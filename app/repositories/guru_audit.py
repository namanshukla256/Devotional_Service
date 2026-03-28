from __future__ import annotations

from dataclasses import dataclass, field
from typing import Protocol

from app.models.domain import GuruAnswerAudit


class GuruAuditRepository(Protocol):
    def add(self, audit: GuruAnswerAudit) -> GuruAnswerAudit:
        """Persist one guru audit record."""

    def list_recent(self, flagged_only: bool = False) -> list[GuruAnswerAudit]:
        """Return recent guru audit records."""


@dataclass(slots=True)
class InMemoryGuruAuditRepository:
    _audits: list[GuruAnswerAudit] = field(default_factory=list)

    def add(self, audit: GuruAnswerAudit) -> GuruAnswerAudit:
        self._audits.append(audit)
        self._audits.sort(key=lambda item: item.created_at, reverse=True)
        return audit

    def list_recent(self, flagged_only: bool = False) -> list[GuruAnswerAudit]:
        if not flagged_only:
            return list(self._audits)
        return [
            audit
            for audit in self._audits
            if audit.refusal_reason is not None or audit.confidence_score < 0.75 or audit.safety_flags
        ]
