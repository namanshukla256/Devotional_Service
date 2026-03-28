from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

from app.models.domain import LanguageCode

PhoneLanguageCode = Literal["en", "hi"]


class ChannelQuickAction(BaseModel):
    action_id: str
    label: str

    model_config = ConfigDict(frozen=True)


class WhatsAppTemplate(BaseModel):
    template_id: str
    language: LanguageCode
    title: str
    category: str
    body: str
    footer: str | None = None
    quick_actions: list[ChannelQuickAction] = Field(default_factory=list)
    notes: list[str] = Field(default_factory=list)

    model_config = ConfigDict(frozen=True)


class IVROption(BaseModel):
    digit: str
    label: str
    prompt_text: str

    model_config = ConfigDict(frozen=True)


class IVRScript(BaseModel):
    script_id: str
    language: PhoneLanguageCode
    title: str
    stage: str
    prompt_text: str
    ssml_text: str
    options: list[IVROption] = Field(default_factory=list)
    fallback_text: str | None = None
    handoff_text: str | None = None
    notes: list[str] = Field(default_factory=list)

    model_config = ConfigDict(frozen=True)
