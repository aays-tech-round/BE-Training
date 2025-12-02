from models.model import db, Responses

class ResponseRepository:
    """
    ORM repository for Responses.
    """

    def add_response(self, response_value: str, user_id: int, question_id: int) -> Responses:
        """
        Add a new response and return it with response_id.
        """
        response = Responses(
            response_value=response_value,
            user_id=user_id,
            question_id=question_id
        )
        db.session.add(response)
        db.session.commit()
        return response

    def get_responses_by_question(self, question_id: int) -> list[Responses]:
        """
        Fetch all responses for a given question.
        Includes user_name and question_text via ORM relationships.
        """
        responses = Responses.query.filter_by(question_id=question_id).all()

        # populate user_name and question_text dynamically
        for r in responses:
            r.user_id = r.user.id if r.user else None 
            r.user_name = r.user.user_name if r.user else None
            r.question_text = r.question.question_text if r.question else None

        return responses

    