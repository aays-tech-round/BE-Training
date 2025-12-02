from models.model import db, Form
from sqlalchemy import text

class FormRepository:
    """
    ORM repository for Form with User relationship.
    """

    def add_form(self, title, description, user_id):
        form = Form(
            title=title,
            description=description,
            user_id=user_id
        )
        db.session.add(form)
        db.session.commit()
        return form

    def get_all_forms(self):
        # Fetch all forms with user infos
        forms = Form.query.join(Form.user).order_by(Form.form_id).all()
        return [self._form_to_dict(f) for f in forms]

    def get_form_by_id(self, form_id):
        form = Form.query.join(Form.user).filter(Form.form_id == form_id).first()
        if not form:
            return None
        return self._form_to_dict(form)

    def get_forms_by_user(self, user_id):
        forms = Form.query.join(Form.user).filter(Form.user_id == user_id).order_by(Form.form_id).all()
        return [self._form_to_dict(f) for f in forms]

    def _form_to_dict(self, form):
        return {
            "form_id": form.form_id,
            "title": form.title,
            "description": form.description,
            "user": {
                "user_id": form.user.user_id,
                "user_name": form.user.user_name,
                "email": form.user.email,
                "role": form.user.role
            } if form.user else None
        }
