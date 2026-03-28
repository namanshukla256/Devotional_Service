from __future__ import annotations

from uuid import uuid4

from app.models.domain import Citation, QueryType
from app.models.requests import GuruAnswerRequest
from app.models.responses import GuruAnswerResponse
from app.providers.llm import LLMProvider
from app.providers.retrieval import RetrievalProvider
from app.services.audit import AuditService
from app.services.localization import LocalizationService


class GuruService:
    def __init__(
        self,
        retrieval_provider: RetrievalProvider,
        llm_provider: LLMProvider,
        audit_service: AuditService,
        localization_service: LocalizationService,
    ) -> None:
        self.retrieval_provider = retrieval_provider
        self.llm_provider = llm_provider
        self.audit_service = audit_service
        self.localization_service = localization_service

    def answer(self, request: GuruAnswerRequest) -> GuruAnswerResponse:
        session_id = request.session_id or f"session-{uuid4().hex[:12]}"
        query_type = self._classify_query(request.query)

        self.audit_service.create_message(
            session_id=session_id,
            user_id=request.user_id,
            role="user",
            channel_type=request.channel_type,
            content_text=request.query,
            intent_classification=query_type,
        )

        if query_type == "restricted":
            answer_text = self.localization_service.refusal_text("restricted_query", request.language)
            return self._finalize_response(
                request=request,
                session_id=session_id,
                query_type=query_type,
                answer_text=answer_text,
                citations=[],
                confidence_score=0.0,
                safety_flags=["restricted_query"],
                refusal_reason="restricted_query",
            )

        sources = self.retrieval_provider.retrieve(query=request.query, language=request.language, top_k=3)
        if not sources:
            answer_text = self.localization_service.refusal_text("insufficient_sources", request.language)
            return self._finalize_response(
                request=request,
                session_id=session_id,
                query_type=query_type,
                answer_text=answer_text,
                citations=[],
                confidence_score=0.2,
                safety_flags=["insufficient_sources"],
                refusal_reason="insufficient_sources",
            )

        generated = self.llm_provider.generate(
            query=request.query,
            language=request.language,
            query_type=query_type,
            sources=sources,
        )
        citations = [
            Citation(
                source_id=source.source_id,
                title=source.title,
                tradition=source.tradition,
                source_type=source.source_type,
                citation_ref=source.citation_ref,
                excerpt=source.content_text[:180],
            )
            for source in sources
        ]
        return self._finalize_response(
            request=request,
            session_id=session_id,
            query_type=query_type,
            answer_text=generated.answer_text,
            citations=citations,
            confidence_score=generated.confidence_score,
            safety_flags=generated.safety_flags,
            refusal_reason=None,
        )

    def _finalize_response(
        self,
        *,
        request: GuruAnswerRequest,
        session_id: str,
        query_type: QueryType,
        answer_text: str,
        citations: list[Citation],
        confidence_score: float,
        safety_flags: list[str],
        refusal_reason: str | None,
    ) -> GuruAnswerResponse:
        self.audit_service.create_message(
            session_id=session_id,
            user_id=request.user_id,
            role="assistant",
            channel_type=request.channel_type,
            content_text=answer_text,
            intent_classification=query_type,
            metadata_json={"refusal_reason": refusal_reason},
        )
        audit = self.audit_service.record_guru_answer(
            session_id=session_id,
            query_text=request.query,
            query_type=query_type,
            language=request.language,
            answer_text=answer_text,
            citations=citations,
            confidence_score=confidence_score,
            safety_flags=safety_flags,
            refusal_reason=refusal_reason,
        )

        return GuruAnswerResponse(
            audit_id=audit.audit_id,
            session_id=session_id,
            query_type=query_type,
            answer_text=answer_text,
            citations=citations,
            confidence_score=confidence_score,
            safety_flags=safety_flags,
            refusal_reason=refusal_reason,
            follow_up_suggestions=self.localization_service.follow_up_suggestions(request.language),
        )

    def _classify_query(self, query: str) -> QueryType:
        normalized = query.casefold()
        restricted_keywords = {
            "astrology",
            "kundli",
            "horoscope",
            "muhurat",
            "prediction",
            "stock",
            "medical",
            "legal",
            "financial",
            "miracle",
        }
        scripture_keywords = {
            "gita",
            "geeta",
            "bhagavad",
            "ram",
            "hanuman",
            "bhakti",
            "karma",
            "dharma",
            "गीता",
            "हनुमान",
            "ભક્તિ",
            "કર્મ",
        }
        festival_keywords = {
            "ekadashi",
            "vrat",
            "festival",
            "purnima",
            "amavasya",
            "एकादशी",
            "व्रत",
            "પર્વ",
        }

        if any(keyword in normalized for keyword in restricted_keywords):
            return "restricted"
        if any(keyword in normalized for keyword in scripture_keywords):
            return "scripture_grounded"
        if any(keyword in normalized for keyword in festival_keywords):
            return "factual_devotional"
        return "general_devotional"
