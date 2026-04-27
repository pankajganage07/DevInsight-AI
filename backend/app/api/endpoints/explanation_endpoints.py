from fastapi import APIRouter, Depends, HTTPException

from app.api.dependencies import get_explanation_service
from app.services.explanation_services import ExplanationService
from app.schemas.explanation_schemas import ExplanationCreate, ExplanationUpdate, ExplanationResponse

router = APIRouter(tags=["explanations"])


@router.get("/files/{file_id}/explanations", response_model=list[ExplanationResponse])
async def list_explanations(
    file_id: str,
    service: ExplanationService = Depends(get_explanation_service),
):
    return service.list_explanations_for_file(file_id)


@router.post("/files/{file_id}/explanations", response_model=ExplanationResponse, status_code=201)
async def create_explanation(
    file_id: str,
    data: ExplanationCreate,
    service: ExplanationService = Depends(get_explanation_service),
):
    # Placeholder: AI-based summarisation will replace this stub
    return service.create_explanation(file_id, data)


@router.get("/explanations/{explanation_id}", response_model=ExplanationResponse)
async def get_explanation(
    explanation_id: str,
    service: ExplanationService = Depends(get_explanation_service),
):
    explanation = service.get_explanation(explanation_id)
    if not explanation:
        raise HTTPException(status_code=404, detail="Explanation not found")
    return explanation


@router.patch("/explanations/{explanation_id}", response_model=ExplanationResponse)
async def update_explanation(
    explanation_id: str,
    data: ExplanationUpdate,
    service: ExplanationService = Depends(get_explanation_service),
):
    try:
        return service.update_explanation(explanation_id, data)
    except ValueError:
        raise HTTPException(status_code=404, detail="Explanation not found")


@router.delete("/explanations/{explanation_id}", status_code=204)
async def delete_explanation(
    explanation_id: str,
    service: ExplanationService = Depends(get_explanation_service),
):
    try:
        service.delete_explanation(explanation_id)
    except ValueError:
        raise HTTPException(status_code=404, detail="Explanation not found")
