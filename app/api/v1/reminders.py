from fastapi import APIRouter, Depends, HTTPException, Query, status

from app.core.dependencies import get_reminder_service
from app.models.domain import ChannelType
from app.models.requests import ReminderSubscribeRequest, ReminderUnsubscribeRequest
from app.models.responses import ReminderSubscriptionResponse
from app.services.panchang import CityNotFoundError
from app.services.reminders import ReminderNotFoundError, ReminderService, ReminderValidationError

router = APIRouter(tags=["reminders"])


@router.get("/reminders/{user_id}", response_model=ReminderSubscriptionResponse)
@router.get("/web/reminders/{user_id}", response_model=ReminderSubscriptionResponse)
def get_active_reminder(
    user_id: str,
    channel_type: ChannelType = Query(default="whatsapp"),
    service: ReminderService = Depends(get_reminder_service),
) -> ReminderSubscriptionResponse:
    try:
        subscription = service.get_active(user_id=user_id, channel_type=channel_type)
    except ReminderNotFoundError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)) from exc
    return ReminderSubscriptionResponse(subscription=subscription)


@router.post("/reminders/subscribe", response_model=ReminderSubscriptionResponse)
@router.post("/web/reminders/subscribe", response_model=ReminderSubscriptionResponse)
def subscribe_reminder(
    request: ReminderSubscribeRequest,
    service: ReminderService = Depends(get_reminder_service),
) -> ReminderSubscriptionResponse:
    try:
        subscription, _message = service.subscribe(request)
    except (CityNotFoundError, ReminderValidationError) as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc)) from exc
    return ReminderSubscriptionResponse(subscription=subscription)


@router.post("/reminders/unsubscribe", response_model=ReminderSubscriptionResponse)
@router.post("/web/reminders/unsubscribe", response_model=ReminderSubscriptionResponse)
def unsubscribe_reminder(
    request: ReminderUnsubscribeRequest,
    service: ReminderService = Depends(get_reminder_service),
) -> ReminderSubscriptionResponse:
    try:
        subscription, _message = service.unsubscribe(request)
    except ReminderNotFoundError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)) from exc
    return ReminderSubscriptionResponse(subscription=subscription)
