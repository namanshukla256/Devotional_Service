from fastapi import APIRouter, Depends, HTTPException, status

from app.core.dependencies import (
    get_content_repository,
    get_delivery_service,
    get_profile_service,
    get_reminder_service,
)
from app.models.responses import (
    ContentSourceListResponse,
    DeliveryFailuresResponse,
    ProfileResponse,
    ReminderDispatchResponse,
)
from app.services.delivery import DeliveryService
from app.services.profile import ProfileNotFoundError, ProfileService
from app.services.reminders import ReminderService

router = APIRouter(tags=["admin"])


@router.get("/users/{user_id}", response_model=ProfileResponse)
def get_user(
    user_id: str,
    service: ProfileService = Depends(get_profile_service),
) -> ProfileResponse:
    try:
        return ProfileResponse(profile=service.get_profile(user_id))
    except ProfileNotFoundError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)) from exc


@router.get("/content-sources", response_model=ContentSourceListResponse)
def list_content_sources(
    repository=Depends(get_content_repository),
) -> ContentSourceListResponse:
    return ContentSourceListResponse(items=repository.list_approved())


@router.get("/reminders/failures", response_model=DeliveryFailuresResponse)
def list_reminder_failures(
    service: DeliveryService = Depends(get_delivery_service),
) -> DeliveryFailuresResponse:
    return DeliveryFailuresResponse(items=service.list_failures())


@router.post("/reminders/dispatch", response_model=ReminderDispatchResponse)
def dispatch_due_reminders(
    service: ReminderService = Depends(get_reminder_service),
) -> ReminderDispatchResponse:
    deliveries = service.dispatch_due()
    return ReminderDispatchResponse(dispatched_count=len(deliveries), deliveries=deliveries)
