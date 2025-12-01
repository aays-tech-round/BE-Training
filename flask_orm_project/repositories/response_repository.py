from models.model import db, Responses, Section
from sqlalchemy import text

class ResponseRepository:
    """
    Repository for performing database operations on Response model.
    """

    def add(self, responses: Responses) -> Responses:
        """
        Add a new response and return it with assigned response_id.
        """
        sql = text("""
            INSERT INTO responses (response_value, user_id, question_id)
            VALUES (:response_value, :user_id, :question_id)
            RETURNING response_id;
        """)
        result = db.session.execute(sql, {
            "response_value": responses.response_value,
            "user_id": responses.user_id,
            "question_id": responses.question_id,
            "question_text": responses.question_text
        })
        db.session.commit()

        responses.response_id = result.scalar()
        return responses

    

class ResponseRepository:
    def get_responses_by_question(self, question_id: int) -> list[Responses]:
        sql = text("""
            SELECT 
                r.response_id,
                r.response_value,
                r.user_id,
                r.question_id,
                u.user_name,
                q.question_text
            FROM responses r
            JOIN app_users u ON r.user_id = u.user_id
            JOIN questions q ON r.question_id = q.question_id
            WHERE r.question_id = :question_id
        """)
        
        result = db.session.execute(sql, {"question_id": question_id})
        rows = result.fetchall()

        return [
            Responses(
                response_id=row[0],
                response_value=row[1],
                user_id=row[2],
                question_id=row[3],
                user_name=row[4],
                question_text=row[5]
            )
            for row in rows
        ]
    

    