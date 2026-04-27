from datetime import datetime
from pydantic import BaseModel


class ExplanationBase(BaseModel):
    explanation: str


class ExplanationCreate(ExplanationBase):
    pass


class ExplanationUpdate(BaseModel):
    explanation: str | None = None


class ExplanationResponse(ExplanationBase):
    id: str
    file_id: str
    created_at: datetime

    model_config = {"from_attributes": True}
