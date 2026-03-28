from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import Protocol

from app.models.domain import ChannelType, ReminderSubscription


class ReminderRepository(Protocol):
    def get_active(self, user_id: str, channel_type: ChannelType) -> ReminderSubscription | None:
        """Return an active reminder subscription for a user and channel."""

    def upsert(self, subscription: ReminderSubscription) -> ReminderSubscription:
        """Persist a reminder subscription."""

    def deactivate(self, user_id: str, channel_type: ChannelType) -> ReminderSubscription | None:
        """Deactivate a reminder subscription."""

    def mark_sent(self, subscription_id: str, sent_at: datetime) -> ReminderSubscription | None:
        """Record a successful reminder send."""

    def list_active(self) -> list[ReminderSubscription]:
        """Return all active subscriptions."""


@dataclass(slots=True)
class InMemoryReminderRepository:
    _subscriptions: dict[str, ReminderSubscription] = field(default_factory=dict)

    def get_active(self, user_id: str, channel_type: ChannelType) -> ReminderSubscription | None:
        for subscription in self._subscriptions.values():
            if (
                subscription.user_id == user_id
                and subscription.channel_type == channel_type
                and subscription.is_active
            ):
                return subscription
        return None

    def upsert(self, subscription: ReminderSubscription) -> ReminderSubscription:
        self._subscriptions[subscription.subscription_id] = subscription
        return subscription

    def deactivate(self, user_id: str, channel_type: ChannelType) -> ReminderSubscription | None:
        subscription = self.get_active(user_id=user_id, channel_type=channel_type)
        if subscription is None:
            return None
        subscription.is_active = False
        subscription.updated_at = datetime.now(subscription.updated_at.tzinfo)
        return subscription

    def mark_sent(self, subscription_id: str, sent_at: datetime) -> ReminderSubscription | None:
        subscription = self._subscriptions.get(subscription_id)
        if subscription is None:
            return None
        subscription.last_sent_at = sent_at
        subscription.updated_at = sent_at
        return subscription

    def list_active(self) -> list[ReminderSubscription]:
        return [subscription for subscription in self._subscriptions.values() if subscription.is_active]
