from __future__ import annotations

from uuid import uuid4

from app.models.domain import Citation, ConversationMessage, GuruAnswerAudit
from app.repositories.conversation_message import ConversationMessageRepository
from app.repositories.guru_audit import GuruAuditRepository


class AuditService:
    def __init__(
        self,
        conversation_repository: ConversationMessageRepository,
        guru_audit_repository: GuruAuditRepository,
    ) -> None:
        self.conversation_repository = conversation_repository
        self.guru_audit_repository = guru_audit_repository

    def record_message(self, message: ConversationMessage) -> ConversationMessage:
        return self.conversation_repository.add(message)

    def create_message(self, **kwargs) -> ConversationMessage:
        message = ConversationMessage(message_id=f"msg-{uuid4().hex[:12]}", **kwargs)
        return self.record_message(message)

    def record_guru_answer(
        self,
        session_id: str,
        query_text: str,
        query_type: str,
        language: str,
        answer_text: str,
        citations: list[Citation],
        confidence_score: float,
        safety_flags: list[str],
        refusal_reason: str | None,
    ) -> GuruAnswerAudit:
        audit = GuruAnswerAudit(
            audit_id=f"audit-{uuid4().hex[:12]}",
            session_id=session_id,
            query_text=query_text,
            query_type=query_type,
            language=language,
            answer_text=answer_text,
            citations=citations,
            confidence_score=confidence_score,
            safety_flags=safety_flags,
            refusal_reason=refusal_reason,
        )
        return self.guru_audit_repository.add(audit)

    def list_recent_guru_answers(self, flagged_only: bool = False) -> list[GuruAnswerAudit]:
        return self.guru_audit_repository.list_recent(flagged_only=flagged_only)
