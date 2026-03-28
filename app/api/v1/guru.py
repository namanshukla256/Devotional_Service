from fastapi import APIRouter, Depends

from app.core.dependencies import get_guru_service
from app.models.requests import GuruAnswerRequest
from app.models.responses import GuruAnswerResponse
from app.services.guru import GuruService

router = APIRouter(tags=["guru"])


@router.post("/guru/answer", response_model=GuruAnswerResponse)
@router.post("/web/guru/answer", response_model=GuruAnswerResponse)
def answer_guru(
    request: GuruAnswerRequest,
    service: GuruService = Depends(get_guru_service),
) -> GuruAnswerResponse:
    return service.answer(request)
