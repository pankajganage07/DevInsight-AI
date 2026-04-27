from datetime import datetime
from pydantic import BaseModel


class FileBase(BaseModel):
    name: str
    content: str
    language: str


class FileCreate(FileBase):
    pass


class FileUpdate(BaseModel):
    name: str | None = None
    content: str | None = None
    language: str | None = None


class FileResponse(FileBase):
    id: str
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}
