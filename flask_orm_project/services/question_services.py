from models.model import Question
from repositories.question_repository import QuestionRepository

class QuestionService:
    """
    Service layer for Question-related business logic.
    """

    def __init__(self):
        self.repo = QuestionRepository()

    def create_question(self, question_text: str, section_id: int) -> Question:
        if not question_text:
            raise ValueError("Question text is required")
        if not section_id:
            raise ValueError("Section ID is required")

        question = Question(question_text=question_text, section_id=section_id)
        return self.repo.add(question)

    def get_questions_by_section(self, section_id: int) -> list[Question]:
        return self.repo.get_by_section(section_id)

    def get_question_by_id(self, question_id: int) -> Question | None:
        question = self.repo.get_by_id(question_id)
        if not question:
            return None
        return question
