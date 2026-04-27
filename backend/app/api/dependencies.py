from fastapi import Depends
from sqlalchemy.orm import Session

from app.db.base import get_db
from app.repositories.file_repository import FileRepository
from app.services.file_services import FileService


def get_file_service(db: Session = Depends(get_db)) -> FileService:
    return FileService(FileRepository(db))
