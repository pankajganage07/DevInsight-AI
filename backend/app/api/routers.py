from fastapi import APIRouter

from app.api.endpoints.file_endpoints import router as file_router

router = APIRouter(prefix="/api/v1")

router.include_router(file_router)
