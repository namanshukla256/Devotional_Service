from __future__ import annotations

from datetime import UTC, datetime, time
from uuid import uuid4
from zoneinfo import ZoneInfo

from app.models.domain import ChannelType, ReminderSubscription
from app.models.requests import ReminderSubscribeRequest, ReminderUnsubscribeRequest
from app.models.responses import PanchangResponse
from app.repositories.city import CityRepository
from app.repositories.reminder import ReminderRepository
from app.services.delivery import DeliveryService
from app.services.localization import LocalizationService
from app.services.panchang import CityNotFoundError, PanchangService


class ReminderValidationError(ValueError):
    """Raised when a reminder request is invalid."""


class ReminderNotFoundError(ValueError):
    """Raised when a reminder subscription cannot be found."""


class ReminderService:
    def __init__(
        self,
        reminder_repository: ReminderRepository,
        city_repository: CityRepository,
        panchang_service: PanchangService,
        localization_service: LocalizationService,
        delivery_service: DeliveryService,
    ) -> None:
        self.reminder_repository = reminder_repository
        self.city_repository = city_repository
        self.panchang_service = panchang_service
        self.localization_service = localization_service
        self.delivery_service = delivery_service

    def subscribe(self, request: ReminderSubscribeRequest) -> tuple[ReminderSubscription, str]:
        self._validate_time_window(request.local_send_time)
        city = self.city_repository.get(request.city_id)
        if city is None or not city.is_active:
            raise CityNotFoundError(f"City '{request.city_id}' is not available.")

        existing = self.reminder_repository.get_active(
            user_id=request.user_id,
            channel_type=request.channel_type,
        )
        now = datetime.now(UTC)
        subscription = ReminderSubscription(
            subscription_id=existing.subscription_id if existing is not None else f"sub-{uuid4().hex[:12]}",
            user_id=request.user_id,
            channel_type=request.channel_type,
            channel_address=request.channel_address,
            local_send_time=request.local_send_time,
            language=request.language,
            city_id=request.city_id,
            timezone=request.timezone,
            is_active=True,
            created_at=existing.created_at if existing is not None else now,
            updated_at=now,
            last_sent_at=existing.last_sent_at if existing is not None else None,
        )
        saved = self.reminder_repository.upsert(subscription)
        confirmation = self.localization_service.reminder_confirmation(
            city=city,
            local_send_time=request.local_send_time,
            language=request.language,
        )
        return saved, confirmation

    def get_active(self, user_id: str, channel_type: ChannelType) -> ReminderSubscription:
        subscription = self.reminder_repository.get_active(
            user_id=user_id,
            channel_type=channel_type,
        )
        if subscription is None:
            raise ReminderNotFoundError("No active reminder subscription was found.")
        return subscription

    def unsubscribe(self, request: ReminderUnsubscribeRequest, language: str = "en") -> tuple[ReminderSubscription, str]:
        subscription = self.reminder_repository.deactivate(
            user_id=request.user_id,
            channel_type=request.channel_type,
        )
        if subscription is None:
            raise ReminderNotFoundError("No active reminder subscription was found.")
        return subscription, self.localization_service.reminder_cancelled(language)  # type: ignore[arg-type]

    def dispatch_due(self, reference_utc: datetime | None = None) -> list:
        now_utc = reference_utc or datetime.now(UTC)
        deliveries = []
        for subscription in self.reminder_repository.list_active():
            if not self._is_due(subscription=subscription, reference_utc=now_utc):
                continue

            local_date = now_utc.astimezone(ZoneInfo(subscription.timezone)).date()
            panchang = self.panchang_service.get_panchang(
                city_id=subscription.city_id,
                language=subscription.language,
                for_date=local_date,
            )
            body = self._render_digest(panchang)
            delivery = self.delivery_service.send_message(
                channel_type=subscription.channel_type,
                destination=subscription.channel_address,
                body=body,
                dedupe_key=f"{subscription.subscription_id}:{local_date.isoformat()}",
                subscription_id=subscription.subscription_id,
            )
            deliveries.append(delivery)
            if delivery.status == "sent":
                self.reminder_repository.mark_sent(subscription.subscription_id, now_utc)
        return deliveries

    def _render_digest(self, panchang: PanchangResponse) -> str:
        from app.models.domain import PanchangCacheEntry

        entry = PanchangCacheEntry(
            cache_key=f"{panchang.city.city_id}:{panchang.language}:{panchang.date.isoformat()}",
            city_id=panchang.city.city_id,
            language=panchang.language,
            date=panchang.date,
            provider_response_json={},
            tithi=panchang.tithi,
            nakshatra=panchang.nakshatra,
            yoga=panchang.yoga,
            karana=panchang.karana,
            sunrise=panchang.sunrise,
            sunset=panchang.sunset,
            festivals=panchang.festivals,
            localized_summary=panchang.summary_text,
            provider_name=panchang.provider_name,
            fetched_at=panchang.generated_at,
        )
        return self.localization_service.reminder_digest(city=panchang.city, entry=entry)

    def _is_due(self, subscription: ReminderSubscription, reference_utc: datetime) -> bool:
        local_zone = ZoneInfo(subscription.timezone)
        local_now = reference_utc.astimezone(local_zone)
        local_time = local_now.timetz().replace(tzinfo=None, second=0, microsecond=0)
        if local_time < subscription.local_send_time:
            return False

        if subscription.last_sent_at is None:
            return True
        last_sent_local = subscription.last_sent_at.astimezone(local_zone).date()
        return last_sent_local < local_now.date()

    def _validate_time_window(self, local_send_time: time) -> None:
        earliest = time(hour=5, minute=30)
        latest = time(hour=8, minute=30)
        if not (earliest <= local_send_time <= latest):
            raise ReminderValidationError("Reminder time must be between 05:30 and 08:30 local time.")
