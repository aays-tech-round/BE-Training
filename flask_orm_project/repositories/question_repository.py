from models.model import db, Question
from sqlalchemy import text

class QuestionRepository:
    """
    Repository for performing database operations on Question model,
    with join to section for relational correctness.
    """

    def add(self, question: Question) -> Question:
        sql = text("""
            INSERT INTO question (question_text, section_id)
            VALUES (:question_text, :section_id)
            RETURNING question_id;
        """)
        result = db.session.execute(sql, {
            "question_text": question.question_text,
            "section_id": question.section_id
        })
        db.session.commit()

        question.question_id = result.scalar()
        return question

    def get_by_section(self, section_id: int) -> list[Question]:
        """
        Fetch all questions in a section.
        Join with section table for relational correctness,
        but return only question_id, question_text, section_id.
        """
        sql = text("""
            SELECT q.question_id, q.question_text, q.section_id
            FROM question q
            JOIN section s ON q.section_id = s.section_id
            WHERE q.section_id = :section_id
        """)
        result = db.session.execute(sql, {"section_id": section_id})
        rows = result.fetchall()

        return [
            Question(
                question_id=row[0],
                question_text=row[1],
                section_id=row[2]
            )
            for row in rows
        ]

    def get_by_id(self, question_id: int) -> Question | None:
        """
        Fetch a single question by ID with join to section.
        """
        sql = text("""
            SELECT q.question_id, q.question_text, q.section_id
            FROM question q
            JOIN section s ON q.section_id = s.section_id
            WHERE q.question_id = :question_id
        """)
        result = db.session.execute(sql, {"question_id": question_id})
        row = result.fetchone()

        if row:
            return Question(
                question_id=row[0],
                question_text=row[1],
                section_id=row[2]
            )
        return None
