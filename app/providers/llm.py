from __future__ import annotations

from typing import Protocol

from app.models.domain import ContentSource, GeneratedAnswer, LanguageCode, QueryType


class LLMProvider(Protocol):
    def generate(
        self,
        query: str,
        language: LanguageCode,
        query_type: QueryType,
        sources: list[ContentSource],
    ) -> GeneratedAnswer:
        """Generate a grounded answer from approved sources."""


class LocalGroundedLLMProvider:
    _prefix = {
        "en": "From the approved sources,",
        "hi": "अनुमोदित स्रोतों के आधार पर,",
        "gu": "મંજૂર સ્રોતોના આધારે,",
    }

    def generate(
        self,
        query: str,
        language: LanguageCode,
        query_type: QueryType,
        sources: list[ContentSource],
    ) -> GeneratedAnswer:
        primary = sources[0]
        supporting = sources[1] if len(sources) > 1 else None
        summary = primary.content_text.strip()
        if supporting is not None:
            summary = f"{summary} {supporting.content_text.strip()}"

        answer_text = f"{self._prefix[language]} {summary}"

        confidence = 0.86 if query_type == "scripture_grounded" else 0.8
        return GeneratedAnswer(
            answer_text=answer_text,
            confidence_score=confidence,
            safety_flags=[],
        )
