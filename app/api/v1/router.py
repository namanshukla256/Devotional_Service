from fastapi import APIRouter

from app.api.v1.guru import router as guru_router
from app.api.v1.panchang import router as panchang_router
from app.api.v1.profile import router as profile_router
from app.api.v1.reminders import router as reminders_router

router = APIRouter()
router.include_router(profile_router)
router.include_router(panchang_router)
router.include_router(guru_router)
router.include_router(reminders_router)
