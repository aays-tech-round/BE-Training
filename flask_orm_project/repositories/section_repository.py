from models.model import db, Section
from sqlalchemy import text

class SectionRepository:
    """
    Repository for performing database operations on Section model.
    """

    def add(self, section: Section) -> Section:
        """
        Add a new section and return it with assigned section_id.
        """
        sql = text("""
            INSERT INTO sections (title, description, form_id)
            VALUES (:title, :description, :form_id)
            RETURNING section_id;
        """)
        result = db.session.execute(sql, {
            "title": section.title,
            "description": section.description,
            "form_id": section.form_id
        })
        db.session.commit()

        section.section_id = result.scalar()
        return section

    def get_by_form(self, form_id: int) -> list[Section]:
        """
        Fetch all sections belonging to a specific form.
        """
        sql = text("SELECT section_id, title, description, form_id FROM sections WHERE form_id = :form_id")
        result = db.session.execute(sql, {"form_id": form_id})
        rows = result.fetchall()

        return [
            Section(section_id=row[0], title=row[1], description=row[2], form_id=row[3])
            for row in rows
        ]

    def get_question_paper(self, form_id: int) -> list[dict]:
        """
        Fetch full question paper (sections + questions) for a given form.
        Assuming questions table exists and related to sections.
        """
        sql = text("""
            SELECT s.section_id, s.title AS section_title, s.description AS section_desc,
                   q.question_id, q.question_text
            FROM sections s
            LEFT JOIN questions q ON s.section_id = q.section_id
            WHERE s.form_id = :form_id
            ORDER BY s.section_id, q.question_id
        """)
        result = db.session.execute(sql, {"form_id": form_id})
        rows = result.fetchall()

        paper = {}
        for row in rows:
            section_id = row[0]
            if section_id not in paper:
                paper[section_id] = {
                    "section_id": section_id,
                    "title": row[1],
                    "description": row[2],
                    "questions": []
                }
            if row[3]:
                paper[section_id]["questions"].append({
                    "question_id": row[3],
                    "question_text": row[4]
                })
        return list(paper.values())
