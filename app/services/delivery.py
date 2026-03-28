from __future__ import annotations

from datetime import timedelta
from uuid import uuid4

from app.models.domain import ChannelType, OutboundDelivery, utcnow
from app.providers.outbound import OutboundMessagingProvider
from app.repositories.delivery import DeliveryRepository


class DeliveryService:
    def __init__(
        self,
        delivery_repository: DeliveryRepository,
        outbound_provider: OutboundMessagingProvider,
    ) -> None:
        self.delivery_repository = delivery_repository
        self.outbound_provider = outbound_provider

    def send_message(
        self,
        *,
        channel_type: ChannelType,
        destination: str,
        body: str,
        dedupe_key: str,
        subscription_id: str | None = None,
    ) -> OutboundDelivery:
        existing = self.delivery_repository.get_by_dedupe_key(dedupe_key)
        if existing is not None:
            return existing

        delivery = OutboundDelivery(
            delivery_id=f"delivery-{uuid4().hex[:12]}",
            subscription_id=subscription_id,
            channel_type=channel_type,
            destination=destination,
            body=body,
            dedupe_key=dedupe_key,
            attempt_count=1,
        )

        success, error = self.outbound_provider.deliver(
            channel_type=channel_type,
            destination=destination,
            body=body,
        )
        if success:
            delivery.status = "sent"
            delivery.sent_at = utcnow()
        else:
            delivery.status = "failed"
            delivery.last_error = error
            delivery.next_attempt_at = utcnow() + timedelta(minutes=10)

        return self.delivery_repository.save(delivery)

    def list_failures(self) -> list[OutboundDelivery]:
        return self.delivery_repository.list_failures()
