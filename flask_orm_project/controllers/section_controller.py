from flask import Blueprint, request, jsonify
from services.section_services import SectionService

section_bp = Blueprint("section_bp", __name__)
section_service = SectionService()  # create service object

# CREATE SECTION
@section_bp.route("/section", methods=["POST"])
def create_section_by_():
    data = request.json
    try:
        new_section = section_service.create_section(
            title=data.get("title"),
            description=data.get("description"),
            form_id=data.get("form_id")
        )
        return jsonify({"message": "Section created successfully", "section_id": new_section.section_id}), 201
    except ValueError as e:
        return jsonify({"error": str(e)}), 400

# GET SECTIONS BY FORM ID
@section_bp.route("/section/<int:form_id>", methods=["GET"])
def get_sections(form_id):
    sections = section_service.get_sections_by_form(form_id)
    if not sections:
        return jsonify({"message": "No sections found for this form"}), 404

    output = [
        {"section_id": s.section_id, "title": s.title, "description": s.description}
        for s in sections
    ]
    return jsonify(output), 200

# GET FULL QUESTION PAPER BY FORM ID
@section_bp.route("/question-paper/<int:form_id>", methods=["GET"])
def get_question_paper(form_id):
    paper = section_service.get_question_paper(form_id)
    if not paper:
        return jsonify({"message": "No question paper found for this form"}), 404
    return jsonify({"sections": paper}), 200

#Get response of a particular userid in the question-paper 
@section_bp.route("/question-paper/<int:form_id>/user/<int:user_id>", methods=["GET"])
def get_question_paper_with_responses(form_id, user_id):
    try:
        paper = section_service.get_question_paper_with_responses(form_id, user_id)

        if not paper:
            return jsonify({"message": "No question paper or responses found"}), 404

        return jsonify(paper), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500
