from models.model import db, Question
from sqlalchemy import text

class QuestionRepository:
    """
    Repository for performing database operations on Question model,
    using SQLAlchemy ORM.
    """

    def add(self, question_text: str, section_id: int) -> Question:
        """
        Add a new question to the database.
        """
        question = Question(
            question_text=question_text,
            section_id=section_id
        )
        db.session.add(question)
        db.session.commit()
        return question

    def get_by_section(self, section_id: int) -> list[Question]:
        """
        Fetch all questions in a section using ORM.
        """
        return Question.query.filter_by(section_id=section_id).all()

    def get_by_id(self, question_id: int) -> Question | None:
        """
        Fetch a single question by ID using ORM.
        """
        return Question.query.filter_by(question_id=question_id).first()
