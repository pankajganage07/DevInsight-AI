from fastapi import APIRouter

from app.api.endpoints.file_endpoints import router as file_router
from backend.app.api.endpoints.explanation_endpoints import router as explanation_router

router = APIRouter(prefix="/api/v1")

router.include_router(file_router)
router.include_router(explanation_router)
