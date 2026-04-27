from fastapi import APIRouter, Depends, HTTPException

from app.api.dependencies import get_file_service
from app.services.file_services import FileService
from app.schemas.file_schemas import FileCreate, FileUpdate, FileResponse

router = APIRouter(prefix="/files", tags=["files"])


@router.get("/", response_model=list[FileResponse])
async def list_files(service: FileService = Depends(get_file_service)):
    return service.list_files()


@router.get("/{file_id}", response_model=FileResponse)
async def get_file(file_id: str, service: FileService = Depends(get_file_service)):
    file = service.get_file(file_id)
    if not file:
        raise HTTPException(status_code=404, detail="File not found")
    return file


@router.post("/", response_model=FileResponse, status_code=201)
async def upload_file(
    file_data: FileCreate, service: FileService = Depends(get_file_service)
):
    return service.create_file(file_data)


@router.patch("/{file_id}", response_model=FileResponse)
async def update_file(
    file_id: str,
    file_data: FileUpdate,
    service: FileService = Depends(get_file_service),
):
    try:
        return service.update_file(file_id, file_data)
    except ValueError:
        raise HTTPException(status_code=404, detail="File not found")


@router.delete("/{file_id}", status_code=204)
async def delete_file(file_id: str, service: FileService = Depends(get_file_service)):
    try:
        service.delete_file(file_id)
    except ValueError:
        raise HTTPException(status_code=404, detail="File not found")
