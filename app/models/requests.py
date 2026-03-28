from __future__ import annotations

from datetime import time

from pydantic import BaseModel

from app.models.domain import ChannelType, LanguageCode


class ProfileUpsertRequest(BaseModel):
    user_id: str
    channel_type: ChannelType
    channel_address: str
    display_name: str | None = None
    preferred_language: LanguageCode = "en"
    city_id: str | None = None
    timezone: str = "Asia/Kolkata"
    tradition_preference: str | None = None
    reminder_opt_in: bool = False


class GuruAnswerRequest(BaseModel):
    query: str
    language: LanguageCode = "en"
    channel_type: ChannelType = "web"
    user_id: str = "anonymous-web-user"
    channel_address: str = "anonymous-web-user"
    session_id: str | None = None


class ReminderSubscribeRequest(BaseModel):
    user_id: str
    channel_type: ChannelType
    channel_address: str
    local_send_time: time
    language: LanguageCode = "en"
    city_id: str
    timezone: str = "Asia/Kolkata"


class ReminderUnsubscribeRequest(BaseModel):
    user_id: str
    channel_type: ChannelType


class InboundWhatsAppRequest(BaseModel):
    event_id: str
    user_external_id: str
    message_text: str
    language: LanguageCode = "en"
    display_name: str | None = None
    city_id: str | None = None
