from fastapi import APIRouter

from app.api.internal.admin import router as admin_router
from app.api.internal.review import router as review_router
from app.api.internal.ui import router as ui_router

router = APIRouter()
router.include_router(review_router)
router.include_router(admin_router)
router.include_router(ui_router)
