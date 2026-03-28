from fastapi import APIRouter, Depends, HTTPException, status

from app.core.dependencies import get_profile_service
from app.models.requests import ProfileUpsertRequest
from app.models.responses import ProfileResponse
from app.services.profile import ProfileNotFoundError, ProfileService

router = APIRouter(tags=["profile"])


@router.post("/profile/upsert", response_model=ProfileResponse)
def upsert_profile(
    request: ProfileUpsertRequest,
    service: ProfileService = Depends(get_profile_service),
) -> ProfileResponse:
    profile = service.upsert_profile(request)
    return ProfileResponse(profile=profile)


@router.get("/profile/{user_id}", response_model=ProfileResponse)
def get_profile(
    user_id: str,
    service: ProfileService = Depends(get_profile_service),
) -> ProfileResponse:
    try:
        profile = service.get_profile(user_id)
    except ProfileNotFoundError as exc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(exc),
        ) from exc

    return ProfileResponse(profile=profile)
