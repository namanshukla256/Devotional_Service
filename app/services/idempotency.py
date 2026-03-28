from __future__ import annotations

from pydantic import BaseModel

from app.models.domain import IdempotencyRecord
from app.repositories.idempotency import IdempotencyRepository


class IdempotencyService:
    def __init__(self, repository: IdempotencyRepository) -> None:
        self.repository = repository

    def get_response(self, event_id: str, response_model: type[BaseModel]) -> BaseModel | None:
        existing = self.repository.get(event_id)
        if existing is None:
            return None

        payload = dict(existing.response_payload)
        payload["duplicate"] = True
        return response_model.model_validate(payload)

    def store_response(self, event_id: str, response: BaseModel) -> IdempotencyRecord:
        record = IdempotencyRecord(
            event_id=event_id,
            response_payload=response.model_dump(mode="json"),
        )
        return self.repository.save(record)
