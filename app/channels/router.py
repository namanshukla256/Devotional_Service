from fastapi import APIRouter

from app.channels.whatsapp import router as whatsapp_router

router = APIRouter()
router.include_router(whatsapp_router, prefix="/channel")
