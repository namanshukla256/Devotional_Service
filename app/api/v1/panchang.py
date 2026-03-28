from datetime import date as date_type

from fastapi import APIRouter, Depends, HTTPException, Query, status

from app.core.dependencies import get_panchang_service
from app.models.domain import LanguageCode
from app.models.responses import CitySearchResponse, PanchangResponse
from app.services.panchang import CityNotFoundError, PanchangService

router = APIRouter(tags=["panchang"])


@router.get("/cities/search", response_model=CitySearchResponse)
def search_cities(
    q: str = Query(min_length=1, description="City name or state"),
    limit: int = Query(default=10, ge=1, le=25),
    service: PanchangService = Depends(get_panchang_service),
) -> CitySearchResponse:
    return CitySearchResponse(items=service.search_cities(query=q, limit=limit))


@router.get("/panchang/today", response_model=PanchangResponse)
def get_panchang(
    city_id: str = Query(description="Canonical city identifier"),
    lang: LanguageCode = Query(default="en"),
    date: date_type | None = Query(default=None),
    service: PanchangService = Depends(get_panchang_service),
) -> PanchangResponse:
    try:
        return service.get_panchang(city_id=city_id, language=lang, for_date=date)
    except CityNotFoundError as exc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(exc),
        ) from exc
