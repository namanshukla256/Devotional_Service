from fastapi import APIRouter

from app.api.internal.router import router as internal_router
from app.api.v1.router import router as v1_router

router = APIRouter()
router.include_router(v1_router, prefix="/v1")
router.include_router(internal_router, prefix="/internal")
