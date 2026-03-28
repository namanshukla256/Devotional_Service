from app.core.container import ServiceContainer, get_container
from app.repositories.content import ContentRepository
from app.services.audit import AuditService
from app.services.delivery import DeliveryService
from app.services.guru import GuruService
from app.services.idempotency import IdempotencyService
from app.services.panchang import PanchangService
from app.services.profile import ProfileService
from app.services.reminders import ReminderService


def get_service_container() -> ServiceContainer:
    return get_container()


def get_panchang_service() -> PanchangService:
    return get_service_container().panchang_service


def get_profile_service() -> ProfileService:
    return get_service_container().profile_service


def get_guru_service() -> GuruService:
    return get_service_container().guru_service


def get_reminder_service() -> ReminderService:
    return get_service_container().reminder_service


def get_audit_service() -> AuditService:
    return get_service_container().audit_service


def get_delivery_service() -> DeliveryService:
    return get_service_container().delivery_service


def get_idempotency_service() -> IdempotencyService:
    return get_service_container().idempotency_service


def get_content_repository() -> ContentRepository:
    return get_service_container().content_repository
