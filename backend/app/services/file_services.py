from app.repositories.file_repository import FileRepository
from app.schemas.file_schemas import FileCreate, FileUpdate
from app.models import File


class FileService:
    def __init__(self, file_repository: FileRepository):
        self.file_repository = file_repository

    def create_file(self, file_data: FileCreate) -> File:
        return self.file_repository.create_file(file_data)

    def update_file(self, file_id: str, file_data: FileUpdate) -> File:
        return self.file_repository.update_file(file_id, file_data)

    def get_file(self, file_id: str) -> File | None:
        return self.file_repository.get_file(file_id)

    def list_files(self) -> list[File]:
        return self.file_repository.list_files()

    def delete_file(self, file_id: str) -> None:
        self.file_repository.delete_file(file_id)
