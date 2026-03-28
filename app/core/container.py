from dataclasses import dataclass
from functools import lru_cache

from app.core.config import get_settings
from app.data.cities import seed_cities
from app.data.content_sources import seed_content_sources
from app.providers.llm import LocalGroundedLLMProvider
from app.providers.outbound import LocalOutboundMessagingProvider
from app.providers.panchang_provider import DemoPanchangProvider
from app.providers.retrieval import SimpleKnowledgeRetriever
from app.repositories.content import InMemoryContentRepository
from app.repositories.conversation_message import InMemoryConversationMessageRepository
from app.repositories.delivery import InMemoryDeliveryRepository
from app.repositories.guru_audit import InMemoryGuruAuditRepository
from app.repositories.idempotency import InMemoryIdempotencyRepository
from app.repositories.city import InMemoryCityRepository
from app.repositories.panchang_cache import InMemoryPanchangCacheRepository
from app.repositories.profile import InMemoryProfileRepository
from app.repositories.reminder import InMemoryReminderRepository
from app.services.audit import AuditService
from app.services.delivery import DeliveryService
from app.services.guru import GuruService
from app.services.idempotency import IdempotencyService
from app.services.localization import LocalizationService
from app.services.panchang import PanchangService
from app.services.profile import ProfileService
from app.services.reminders import ReminderService


@dataclass(slots=True)
class ServiceContainer:
    panchang_service: PanchangService
    profile_service: ProfileService
    guru_service: GuruService
    reminder_service: ReminderService
    audit_service: AuditService
    delivery_service: DeliveryService
    idempotency_service: IdempotencyService
    content_repository: InMemoryContentRepository


@lru_cache
def get_container() -> ServiceContainer:
    settings = get_settings()

    city_repository = InMemoryCityRepository(seed_cities())
    content_repository = InMemoryContentRepository(seed_content_sources())
    panchang_cache = InMemoryPanchangCacheRepository()
    panchang_provider = DemoPanchangProvider()
    profile_repository = InMemoryProfileRepository()
    conversation_repository = InMemoryConversationMessageRepository()
    guru_audit_repository = InMemoryGuruAuditRepository()
    reminder_repository = InMemoryReminderRepository()
    idempotency_repository = InMemoryIdempotencyRepository()
    delivery_repository = InMemoryDeliveryRepository()

    localization_service = LocalizationService()
    audit_service = AuditService(
        conversation_repository=conversation_repository,
        guru_audit_repository=guru_audit_repository,
    )
    panchang_service = PanchangService(
        city_repository=city_repository,
        cache_repository=panchang_cache,
        provider=panchang_provider,
        localization_service=localization_service,
        cache_ttl_seconds=settings.panchang_cache_ttl_seconds,
    )
    profile_service = ProfileService(
        profile_repository=profile_repository,
        city_repository=city_repository,
    )
    retrieval_provider = SimpleKnowledgeRetriever(content_repository=content_repository)
    guru_service = GuruService(
        retrieval_provider=retrieval_provider,
        llm_provider=LocalGroundedLLMProvider(),
        audit_service=audit_service,
        localization_service=localization_service,
    )
    delivery_service = DeliveryService(
        delivery_repository=delivery_repository,
        outbound_provider=LocalOutboundMessagingProvider(),
    )
    reminder_service = ReminderService(
        reminder_repository=reminder_repository,
        city_repository=city_repository,
        panchang_service=panchang_service,
        localization_service=localization_service,
        delivery_service=delivery_service,
    )
    idempotency_service = IdempotencyService(repository=idempotency_repository)

    return ServiceContainer(
        panchang_service=panchang_service,
        profile_service=profile_service,
        guru_service=guru_service,
        reminder_service=reminder_service,
        audit_service=audit_service,
        delivery_service=delivery_service,
        idempotency_service=idempotency_service,
        content_repository=content_repository,
    )
