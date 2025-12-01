from repositories.form_repository import FormRepository
from models.model import Form

class FormService:
    def __init__(self):
        self.repo = FormRepository()

    def create_form(self, title: str, description: str, user_id: int) -> Form:
        new_form = Form(title=title, description=description, user_id=user_id)
        return self.repo.add(new_form)

    def get_all_forms(self) -> list[dict]:
        return self.repo.get_all()

    def get_form_by_id(self, form_id: int) -> dict:
        form = self.repo.get_by_id(form_id)
        if not form:
            raise ValueError(f"Form with ID {form_id} not found")
        return form

    def get_forms_by_user(self, user_id: int) -> list[dict]:
        return self.repo.get_by_user(user_id)
