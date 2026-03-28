from __future__ import annotations

from dataclasses import dataclass, field
from typing import Protocol

from app.models.domain import ChannelType, UserProfile


class ProfileRepository(Protocol):
    def get(self, user_id: str) -> UserProfile | None:
        """Return a profile by user id."""

    def get_by_channel(self, channel_type: ChannelType, channel_address: str) -> UserProfile | None:
        """Return a profile by channel identity."""

    def upsert(self, profile: UserProfile) -> UserProfile:
        """Insert or replace a user profile."""


@dataclass(slots=True)
class InMemoryProfileRepository:
    _profiles: dict[str, UserProfile] = field(default_factory=dict)

    def get(self, user_id: str) -> UserProfile | None:
        return self._profiles.get(user_id)

    def get_by_channel(self, channel_type: ChannelType, channel_address: str) -> UserProfile | None:
        for profile in self._profiles.values():
            if profile.channel_type == channel_type and profile.channel_address == channel_address:
                return profile
        return None

    def upsert(self, profile: UserProfile) -> UserProfile:
        self._profiles[profile.user_id] = profile
        return profile
