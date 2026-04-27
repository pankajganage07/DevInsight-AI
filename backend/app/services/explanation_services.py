from app.repositories.explanation_repository import ExplanationRepository
from app.schemas.explanation_schemas import ExplanationCreate, ExplanationUpdate
from app.models import Explanation


class ExplanationService:
    def __init__(self, explanation_repository: ExplanationRepository):
        self.explanation_repository = explanation_repository

    def create_explanation(self, file_id: str, data: ExplanationCreate) -> Explanation:
        # Placeholder: AI summary generation will be wired here
        return self.explanation_repository.create_explanation(file_id, data)

    def get_explanation(self, explanation_id: str) -> Explanation | None:
        return self.explanation_repository.get_explanation(explanation_id)

    def list_explanations_for_file(self, file_id: str) -> list[Explanation]:
        return self.explanation_repository.list_explanations_for_file(file_id)

    def update_explanation(self, explanation_id: str, data: ExplanationUpdate) -> Explanation:
        return self.explanation_repository.update_explanation(explanation_id, data)

    def delete_explanation(self, explanation_id: str) -> None:
        self.explanation_repository.delete_explanation(explanation_id)
