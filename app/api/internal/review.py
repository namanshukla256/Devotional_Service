from fastapi import APIRouter, Depends, Query

from app.core.dependencies import get_audit_service
from app.models.responses import GuruAuditListResponse
from app.services.audit import AuditService

router = APIRouter(tags=["review"])


@router.get("/review/guru-answers", response_model=GuruAuditListResponse)
def list_guru_answers(
    flagged_only: bool = Query(default=False),
    service: AuditService = Depends(get_audit_service),
) -> GuruAuditListResponse:
    return GuruAuditListResponse(items=service.list_recent_guru_answers(flagged_only=flagged_only))
