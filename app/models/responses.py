from __future__ import annotations

from datetime import date, datetime, time

from pydantic import BaseModel, Field

from app.models.domain import (
    Citation,
    City,
    ContentSource,
    GuruAnswerAudit,
    LanguageCode,
    OutboundDelivery,
    ReminderSubscription,
    UserProfile,
    utcnow,
)


class HealthResponse(BaseModel):
    status: str
    environment: str
    checked_at: datetime = Field(default_factory=utcnow)


class CitySearchResponse(BaseModel):
    items: list[City]


class PanchangResponse(BaseModel):
    city: City
    language: LanguageCode
    date: date
    tithi: str
    nakshatra: str
    yoga: str
    karana: str
    sunrise: time
    sunset: time
    festivals: list[str]
    provider_name: str
    generated_at: datetime
    summary_text: str
    cache_hit: bool


class ProfileResponse(BaseModel):
    profile: UserProfile


class GuruAnswerResponse(BaseModel):
    audit_id: str
    session_id: str
    query_type: str
    answer_text: str
    citations: list[Citation]
    confidence_score: float
    safety_flags: list[str]
    refusal_reason: str | None = None
    follow_up_suggestions: list[str]


class ReminderSubscriptionResponse(BaseModel):
    subscription: ReminderSubscription


class ReminderDispatchResponse(BaseModel):
    dispatched_count: int
    deliveries: list[OutboundDelivery]


class GuruAuditListResponse(BaseModel):
    items: list[GuruAnswerAudit]


class ContentSourceListResponse(BaseModel):
    items: list[ContentSource]


class DeliveryFailuresResponse(BaseModel):
    items: list[OutboundDelivery]


class WebhookProcessResponse(BaseModel):
    status: str
    duplicate: bool
    response_text: str
    processed_at: datetime = Field(default_factory=utcnow)
