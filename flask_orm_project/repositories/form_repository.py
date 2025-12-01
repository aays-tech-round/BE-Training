from models.model import db, Form
from sqlalchemy import text

class FormRepository:
    """
    Repository for Form model with joins to fetch user info.
    """

    def add(self, form: Form) -> Form:
        sql = text("""
            INSERT INTO forms (title, description, user_id)
            VALUES (:title, :description, :user_id)
            RETURNING form_id;
        """)
        result = db.session.execute(sql, {
            "title": form.title,
            "description": form.description,
            "user_id": form.user_id
        })
        db.session.commit()
        form.form_id = result.scalar()
        return form

    def get_all(self) -> list[dict]:
        """
        Fetch all forms with their associated user info.
        """
        sql = text("""
            SELECT f.form_id, f.title, f.description,
                   u.user_id, u.user_name, u.email, u.role
            FROM forms f
            JOIN app_users u ON f.user_id = u.user_id
            ORDER BY f.form_id
        """)
        result = db.session.execute(sql)
        rows = result.fetchall()

        return [
            {
                "form_id": row[0],
                "title": row[1],
                "description": row[2],
                "user": {
                    "user_id": row[3],
                    "user_name": row[4],
                    "email": row[5],
                    "role": row[6]
                }
            }
            for row in rows
        ]

    def get_by_id(self, form_id: int) -> dict | None:
        sql = text("""
            SELECT f.form_id, f.title, f.description,
                   u.user_id, u.user_name, u.email, u.role
            FROM forms f
            JOIN app_users u ON f.user_id = u.user_id
            WHERE f.form_id = :form_id
        """)
        result = db.session.execute(sql, {"form_id": form_id})
        row = result.fetchone()

        if row:
            return {
                "form_id": row[0],
                "title": row[1],
                "description": row[2],
                "user": {
                    "user_id": row[3],
                    "user_name": row[4],
                    "email": row[5],
                    "role": row[6]
                }
            }
        return None

    def get_by_user(self, user_id: int) -> list[dict]:
        sql = text("""
            SELECT f.form_id, f.title, f.description,
                   u.user_id, u.user_name, u.email, u.role
            FROM forms f
            JOIN app_users u ON f.user_id = u.user_id
            WHERE f.user_id = :user_id
            ORDER BY f.form_id
        """)
        result = db.session.execute(sql, {"user_id": user_id})
        rows = result.fetchall()

        return [
            {
                "form_id": row[0],
                "title": row[1],
                "description": row[2],
                "user": {
                    "user_id": row[3],
                    "user_name": row[4],
                    "email": row[5],
                    "role": row[6]
                }
            }
            for row in rows
        ]
