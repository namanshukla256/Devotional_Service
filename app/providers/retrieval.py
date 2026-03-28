from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Protocol

from app.models.domain import ContentSource, LanguageCode
from app.repositories.content import ContentRepository


class RetrievalProvider(Protocol):
    def retrieve(self, query: str, language: LanguageCode, top_k: int = 3) -> list[ContentSource]:
        """Return the highest-scoring approved sources for a query."""


@dataclass(slots=True)
class SimpleKnowledgeRetriever:
    content_repository: ContentRepository

    def retrieve(self, query: str, language: LanguageCode, top_k: int = 3) -> list[ContentSource]:
        query_tokens = self._tokens(query)
        language_candidates = self.content_repository.list_approved(language=language)
        fallback_candidates = self.content_repository.list_approved()

        scored = self._score_sources(language_candidates, query_tokens)
        if not scored:
            scored = self._score_sources(fallback_candidates, query_tokens)

        return [source for _, source in scored[:top_k]]

    def _score_sources(
        self,
        sources: list[ContentSource],
        query_tokens: set[str],
    ) -> list[tuple[int, ContentSource]]:
        scored: list[tuple[int, ContentSource]] = []
        for source in sources:
            haystack = " ".join(
                [source.title, source.content_text, source.citation_ref, source.tradition],
            ).casefold()
            score = sum(1 for token in query_tokens if token in haystack)
            if score > 0:
                scored.append((score, source))

        scored.sort(key=lambda item: (-item[0], item[1].title))
        return scored

    def _tokens(self, query: str) -> set[str]:
        return {token for token in re.findall(r"[a-zA-Z\u0900-\u097F\u0A80-\u0AFF]+", query.casefold()) if len(token) > 1}
