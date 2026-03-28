from __future__ import annotations

from app.models.domain import ChannelType, UserProfile, utcnow
from app.models.requests import ProfileUpsertRequest
from app.repositories.city import CityRepository
from app.repositories.profile import ProfileRepository
from app.services.panchang import CityNotFoundError


class ProfileNotFoundError(ValueError):
    """Raised when a user profile does not exist."""


class ProfileService:
    def __init__(
        self,
        profile_repository: ProfileRepository,
        city_repository: CityRepository | None = None,
    ) -> None:
        self.profile_repository = profile_repository
        self.city_repository = city_repository

    def get_profile(self, user_id: str) -> UserProfile:
        profile = self.profile_repository.get(user_id)
        if profile is None:
            raise ProfileNotFoundError(f"Profile '{user_id}' was not found.")
        return profile

    def get_by_channel(self, channel_type: ChannelType, channel_address: str) -> UserProfile | None:
        return self.profile_repository.get_by_channel(channel_type=channel_type, channel_address=channel_address)

    def upsert_profile(self, request: ProfileUpsertRequest) -> UserProfile:
        if request.city_id is not None and self.city_repository is not None:
            city = self.city_repository.get(request.city_id)
            if city is None or not city.is_active:
                raise CityNotFoundError(f"City '{request.city_id}' is not available.")

        now = utcnow()
        existing = self.profile_repository.get(request.user_id)

        created_at = existing.created_at if existing is not None else now
        profile = UserProfile(
            user_id=request.user_id,
            channel_type=request.channel_type,
            channel_address=request.channel_address,
            display_name=request.display_name,
            preferred_language=request.preferred_language,
            city_id=request.city_id,
            timezone=request.timezone,
            tradition_preference=request.tradition_preference,
            reminder_opt_in=request.reminder_opt_in,
            created_at=created_at,
            last_active_at=now,
        )
        return self.profile_repository.upsert(profile)
