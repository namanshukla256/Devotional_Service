from __future__ import annotations

from datetime import UTC, date, datetime, time
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field

LanguageCode = Literal["en", "hi", "gu"]
ChannelType = Literal["whatsapp", "phone", "web"]
SourceType = Literal["scripture", "commentary", "faq", "festival_reference"]
ApprovalStatus = Literal["pending", "approved", "rejected", "retired"]
MessageRole = Literal["user", "assistant", "system"]
ContentType = Literal["text", "quick_reply", "audio_transcript"]
QueryType = Literal["factual_devotional", "scripture_grounded", "restricted", "general_devotional"]
ReminderScheduleType = Literal["daily"]
DeliveryStatus = Literal["pending", "sent", "failed"]


def utcnow() -> datetime:
    return datetime.now(UTC)


class City(BaseModel):
    city_id: str
    name_en: str
    name_local: str
    state: str
    country: str = "India"
    latitude: float
    longitude: float
    timezone: str = "Asia/Kolkata"
    is_active: bool = True

    model_config = ConfigDict(frozen=True)


class ContentSource(BaseModel):
    source_id: str
    title: str
    language: LanguageCode
    tradition: str
    source_type: SourceType
    citation_ref: str
    storage_path: str
    approval_status: ApprovalStatus = "approved"
    approved_by: str | None = None
    approved_at: datetime | None = None
    last_reviewed_at: datetime | None = None
    created_at: datetime = Field(default_factory=utcnow)
    content_text: str


class Citation(BaseModel):
    source_id: str
    title: str
    tradition: str
    source_type: SourceType
    citation_ref: str
    excerpt: str


class PanchangRecord(BaseModel):
    city_id: str
    language: LanguageCode
    date: date
    tithi: str
    nakshatra: str
    yoga: str
    karana: str
    sunrise: time
    sunset: time
    festivals: list[str] = Field(default_factory=list)
    provider_name: str
    generated_at: datetime = Field(default_factory=utcnow)


class PanchangCacheEntry(BaseModel):
    cache_key: str
    city_id: str
    language: LanguageCode
    date: date
    provider_response_json: dict[str, Any]
    tithi: str
    nakshatra: str
    yoga: str
    karana: str
    sunrise: time
    sunset: time
    festivals: list[str] = Field(default_factory=list)
    localized_summary: str
    provider_name: str
    fetched_at: datetime = Field(default_factory=utcnow)
    ttl_seconds: int = 21600


class ConversationMessage(BaseModel):
    message_id: str
    session_id: str
    user_id: str
    role: MessageRole
    channel_type: ChannelType
    content_text: str
    content_type: ContentType = "text"
    intent_classification: str | None = None
    metadata_json: dict[str, Any] = Field(default_factory=dict)
    created_at: datetime = Field(default_factory=utcnow)


class GuruAnswerAudit(BaseModel):
    audit_id: str
    session_id: str
    query_text: str
    query_type: QueryType
    language: LanguageCode
    answer_text: str
    citations: list[Citation] = Field(default_factory=list)
    confidence_score: float
    safety_flags: list[str] = Field(default_factory=list)
    refusal_reason: str | None = None
    created_at: datetime = Field(default_factory=utcnow)


class ReminderSubscription(BaseModel):
    subscription_id: str
    user_id: str
    channel_type: ChannelType
    channel_address: str
    schedule_type: ReminderScheduleType = "daily"
    local_send_time: time
    language: LanguageCode
    city_id: str
    timezone: str = "Asia/Kolkata"
    is_active: bool = True
    last_sent_at: datetime | None = None
    created_at: datetime = Field(default_factory=utcnow)
    updated_at: datetime = Field(default_factory=utcnow)


class UserProfile(BaseModel):
    user_id: str
    channel_type: ChannelType
    channel_address: str
    display_name: str | None = None
    preferred_language: LanguageCode = "en"
    city_id: str | None = None
    timezone: str = "Asia/Kolkata"
    tradition_preference: str | None = None
    reminder_opt_in: bool = False
    created_at: datetime = Field(default_factory=utcnow)
    last_active_at: datetime = Field(default_factory=utcnow)


class OutboundDelivery(BaseModel):
    delivery_id: str
    subscription_id: str | None = None
    channel_type: ChannelType
    destination: str
    body: str
    dedupe_key: str
    status: DeliveryStatus = "pending"
    attempt_count: int = 0
    last_error: str | None = None
    next_attempt_at: datetime | None = None
    created_at: datetime = Field(default_factory=utcnow)
    sent_at: datetime | None = None


class IdempotencyRecord(BaseModel):
    event_id: str
    response_payload: dict[str, Any]
    processed_at: datetime = Field(default_factory=utcnow)


class GeneratedAnswer(BaseModel):
    answer_text: str
    confidence_score: float
    safety_flags: list[str] = Field(default_factory=list)
