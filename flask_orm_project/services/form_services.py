from repositories.form_repository import FormRepository

class FormService:
    def __init__(self):
        self.repo = FormRepository()

    def create_form(self, title, description, user_id):
        """
        Creates a new form.
        """
        return self.repo.add_form(title, description, user_id)

    def get_all_forms(self) -> list[dict]:
        return self.repo.get_all_forms()

    def get_form_by_id(self, form_id: int) -> dict:
        form = self.repo.get_form_by_id(form_id)
        if not form:
            raise ValueError(f"Form with ID {form_id} not found")
        return form

    def get_forms_by_user(self, user_id: int) -> list[dict]:
        return self.repo.get_forms_by_user(user_id)
