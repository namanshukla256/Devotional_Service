from __future__ import annotations

from fastapi import APIRouter, Depends

from app.core.dependencies import (
    get_guru_service,
    get_idempotency_service,
    get_panchang_service,
    get_profile_service,
    get_reminder_service,
)
from app.models.requests import GuruAnswerRequest, InboundWhatsAppRequest, ProfileUpsertRequest, ReminderSubscribeRequest
from app.models.responses import WebhookProcessResponse
from app.services.guru import GuruService
from app.services.idempotency import IdempotencyService
from app.services.panchang import PanchangService
from app.services.profile import ProfileService
from app.services.reminders import ReminderService

router = APIRouter(tags=["whatsapp"])


@router.post("/whatsapp/inbound", response_model=WebhookProcessResponse)
def process_whatsapp_inbound(
    request: InboundWhatsAppRequest,
    profile_service: ProfileService = Depends(get_profile_service),
    panchang_service: PanchangService = Depends(get_panchang_service),
    guru_service: GuruService = Depends(get_guru_service),
    reminder_service: ReminderService = Depends(get_reminder_service),
    idempotency_service: IdempotencyService = Depends(get_idempotency_service),
) -> WebhookProcessResponse:
    cached = idempotency_service.get_response(request.event_id, WebhookProcessResponse)
    if cached is not None:
        return cached

    user_id = f"wa-{request.user_external_id}"
    existing_profile = profile_service.get_by_channel("whatsapp", request.user_external_id)
    profile = profile_service.upsert_profile(
        ProfileUpsertRequest(
            user_id=existing_profile.user_id if existing_profile is not None else user_id,
            channel_type="whatsapp",
            channel_address=request.user_external_id,
            display_name=request.display_name or (existing_profile.display_name if existing_profile else None),
            preferred_language=request.language,
            city_id=request.city_id or (existing_profile.city_id if existing_profile else None),
            timezone=existing_profile.timezone if existing_profile else "Asia/Kolkata",
            reminder_opt_in=existing_profile.reminder_opt_in if existing_profile else False,
        ),
    )

    normalized = request.message_text.casefold()
    response_text: str
    if any(keyword in normalized for keyword in ("panchang", "today", "aaj", "आज")):
        if profile.city_id is None:
            response_text = "Please share your city first so I can answer accurately."
        else:
            response_text = panchang_service.get_panchang(
                city_id=profile.city_id,
                language=request.language,
            ).summary_text
    elif "reminder" in normalized or "रिमाइंडर" in normalized or "સ્મરણ" in normalized:
        if profile.city_id is None:
            response_text = "Please share your city first so I can set your reminder."
        else:
            _subscription, response_text = reminder_service.subscribe(
                ReminderSubscribeRequest(
                    user_id=profile.user_id,
                    channel_type="whatsapp",
                    channel_address=profile.channel_address,
                    local_send_time="06:30:00",
                    language=request.language,
                    city_id=profile.city_id,
                    timezone=profile.timezone,
                ),
            )
    else:
        guru_response = guru_service.answer(
            GuruAnswerRequest(
                query=request.message_text,
                language=request.language,
                channel_type="whatsapp",
                user_id=profile.user_id,
                channel_address=profile.channel_address,
            ),
        )
        if guru_response.citations:
            response_text = f"{guru_response.answer_text}\nSource: {guru_response.citations[0].citation_ref}"
        else:
            response_text = guru_response.answer_text

    response = WebhookProcessResponse(
        status="processed",
        duplicate=False,
        response_text=response_text,
    )
    idempotency_service.store_response(request.event_id, response)
    return response
