from fastapi import Depends
from sqlalchemy.orm import Session

from app.db.base import get_db
from app.repositories.file_repository import FileRepository
from app.repositories.explanation_repository import ExplanationRepository
from app.services.file_services import FileService
from app.services.explanation_services import ExplanationService


def get_file_service(db: Session = Depends(get_db)) -> FileService:
    return FileService(FileRepository(db))


def get_explanation_service(db: Session = Depends(get_db)) -> ExplanationService:
    return ExplanationService(ExplanationRepository(db))
