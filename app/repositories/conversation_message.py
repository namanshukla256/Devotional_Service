from __future__ import annotations

from dataclasses import dataclass, field
from typing import Protocol

from app.models.domain import ConversationMessage


class ConversationMessageRepository(Protocol):
    def add(self, message: ConversationMessage) -> ConversationMessage:
        """Persist a conversation message."""

    def list_for_session(self, session_id: str) -> list[ConversationMessage]:
        """Return all messages for a session."""


@dataclass(slots=True)
class InMemoryConversationMessageRepository:
    _messages: list[ConversationMessage] = field(default_factory=list)

    def add(self, message: ConversationMessage) -> ConversationMessage:
        self._messages.append(message)
        return message

    def list_for_session(self, session_id: str) -> list[ConversationMessage]:
        return [message for message in self._messages if message.session_id == session_id]
