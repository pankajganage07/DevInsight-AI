import uuid
from datetime import datetime, timezone

from sqlalchemy.orm import Session

from app.models import File
from app.schemas.file_schemas import FileCreate, FileUpdate


class FileRepository:
    def __init__(self, db: Session):
        self.db = db

    def create_file(self, file_data: FileCreate) -> File:
        new_file = File(
            id=str(uuid.uuid4()),
            created_at=datetime.now(timezone.utc),
            updated_at=datetime.now(timezone.utc),
            **file_data.model_dump(),
        )
        self.db.add(new_file)
        self.db.commit()
        self.db.refresh(new_file)
        return new_file

    def update_file(self, file_id: str, file_data: FileUpdate) -> File:
        file = self.db.query(File).filter(File.id == file_id).first()
        if not file:
            raise ValueError("File not found")
        for key, value in file_data.model_dump(exclude_unset=True).items():
            setattr(file, key, value)
        file.updated_at = datetime.now(timezone.utc)
        self.db.commit()
        self.db.refresh(file)
        return file

    def get_file(self, file_id: str) -> File:
        return self.db.query(File).filter(File.id == file_id).first()

    def list_files(self) -> list[File]:
        return self.db.query(File).all()

    def delete_file(self, file_id: str) -> None:
        file = self.db.query(File).filter(File.id == file_id).first()
        if not file:
            raise ValueError("File not found")
        self.db.delete(file)
        self.db.commit()


