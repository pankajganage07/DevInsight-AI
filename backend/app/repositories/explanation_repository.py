import uuid
from datetime import datetime, timezone
from sqlalchemy.orm import Session
from app.models import Explanation
from app.schemas.explanation_schemas import ExplanationCreate, ExplanationUpdate


class ExplanationRepository:
    def __init__(self, db: Session):
        self.db = db

    def create_explanation(self, file_id: str, data: ExplanationCreate) -> Explanation:
        new_explanation = Explanation(
            id=str(uuid.uuid4()),
            file_id=file_id,
            created_at=datetime.now(timezone.utc),
            **data.model_dump(),
        )
        self.db.add(new_explanation)
        self.db.commit()
        self.db.refresh(new_explanation)
        return new_explanation

    def get_explanation(self, explanation_id: str) -> Explanation | None:
        return self.db.query(Explanation).filter(Explanation.id == explanation_id).first()

    def list_explanations_for_file(self, file_id: str) -> list[Explanation]:
        return self.db.query(Explanation).filter(Explanation.file_id == file_id).all()

    def update_explanation(self, explanation_id: str, data: ExplanationUpdate) -> Explanation:
        explanation = self.db.query(Explanation).filter(Explanation.id == explanation_id).first()
        if not explanation:
            raise ValueError("Explanation not found")
        for key, value in data.model_dump(exclude_unset=True).items():
            setattr(explanation, key, value)
        self.db.commit()
        self.db.refresh(explanation)
        return explanation

    def delete_explanation(self, explanation_id: str) -> None:
        explanation = self.db.query(Explanation).filter(Explanation.id == explanation_id).first()
        if not explanation:
            raise ValueError("Explanation not found")
        self.db.delete(explanation)
        self.db.commit()
