from models.model import db, Section, Question, Responses
from sqlalchemy import text

class SectionRepository:
    """
    ORM Repository for Section model.
    """

    def add(self, section: Section) -> Section:
        db.session.add(section)
        db.session.commit()
        return section

    def get_by_form(self, form_id: int) -> list[Section]:
        """
        Return all sections belonging to a form.
        """
        return Section.query.filter_by(form_id=form_id).all()

    def get_question_paper(self, form_id: int) -> list[dict]:
        """
        Fetch full question paper (sections + questions).
        ORM Version — no raw SQL.
        """
        sections = Section.query.filter_by(form_id=form_id).all()
        paper = []

        for section in sections:
            section_dict = {
                "section_id": section.section_id,
                "title": section.title,
                "description": section.description,
                "questions": []
            }

            for q in section.questions:  # ORM relationship
                section_dict["questions"].append({
                    "question_id": q.question_id,
                    "question_text": q.question_text
                })

            paper.append(section_dict)

        return paper

    
    #Question Paper + Responses 

    def get_question_paper_with_responses(self, form_id: int, user_id: int) -> list[dict]:
        """
        Build a full question paper including user's responses.
        ORM based — no SQL.
        """
        
        sections = Section.query.filter_by(form_id=form_id).all()

        if not sections:
            return []

        output = []

        for section in sections:
            section_dict = {
                "section_id": section.section_id,
                "title": section.title,
                "description": section.description,
                "questions": []
            }

            for question in section.questions:  # ORM relationship Section → Questions

                # Fetch user response for this question
                response = Responses.query.filter_by(
                    user_id=user_id,
                    question_id=question.question_id
                ).first()

                section_dict["questions"].append({
                    "question_id": question.question_id,
                    "question_text": question.question_text,
                    "response_value": response.response_value if response else None
                })

            output.append(section_dict)

        return output
