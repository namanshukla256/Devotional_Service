from __future__ import annotations

from typing import Protocol

from app.models.domain import ChannelType


class OutboundMessagingProvider(Protocol):
    def deliver(self, channel_type: ChannelType, destination: str, body: str) -> tuple[bool, str | None]:
        """Deliver an outbound message and return success plus optional error."""


class LocalOutboundMessagingProvider:
    def deliver(self, channel_type: ChannelType, destination: str, body: str) -> tuple[bool, str | None]:
        if "fail" in destination.casefold():
            return False, f"{channel_type} delivery simulation failed for destination '{destination}'."
        if not body.strip():
            return False, "Message body was empty."
        return True, None
