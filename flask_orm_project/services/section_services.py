from models.model import Section
from repositories.section_repository import SectionRepository
from repositories.question_repository import QuestionRepository
from repositories.response_repository import ResponseRepository

class SectionService:
    """
    Service layer for Section-related business logic.
    """

    def __init__(self):
        self.repo = SectionRepository()

    def create_section(self, title: str, description: str, form_id: int) -> Section:
        if not title:
            raise ValueError("Section title is required")
        if not form_id:
            raise ValueError("Form ID is required")

        section = Section(title=title, description=description, form_id=form_id)
        return self.repo.add(section)

    def get_sections_by_form(self, form_id: int) -> list[Section]:
        return self.repo.get_by_form(form_id)

    def get_question_paper(self, form_id: int) -> list[dict]:
        return self.repo.get_question_paper(form_id)
    
    def get_question_paper_with_responses(self, form_id: int, user_id: int) -> list[dict]:
        return self.repo.get_question_paper_with_responses(form_id, user_id)