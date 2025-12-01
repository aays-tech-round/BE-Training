from flask import Blueprint, request, jsonify
from services.question_services import QuestionService

question_bp = Blueprint("question_bp", __name__)
question_service = QuestionService()  # instance-based service object

# CREATE QUESTION
@question_bp.route("/questions", methods=["POST"])
def create_question():
    data = request.json
    try:
        new_question = question_service.create_question(
            question_text=data.get("question_text"),
            section_id=data.get("section_id")
        )
        return jsonify({
            "message": "Question created successfully",
            "question_id": new_question.question_id
        }), 201

    except ValueError as e:
        return jsonify({"error": str(e)}), 400

# GET QUESTIONS BY SECTION
@question_bp.route("/questions/section/<int:section_id>", methods=["GET"])
def get_questions_by_section(section_id):
    try:
        questions = question_service.get_questions_by_section(section_id)
        if not questions:
            return jsonify({"message": "No questions found for this section"}), 404

        output = [
            {"question_id": q.question_id, "question_text": q.question_text}
            for q in questions
        ]
        return jsonify(output), 200

    except ValueError as e:
        return jsonify({"error": str(e)}), 404

# GET QUESTION BY ID
@question_bp.route("/questions/<int:question_id>", methods=["GET"])
def get_question_by_id(question_id):
    question = question_service.get_question_by_id(question_id)
    if not question:
        return jsonify({"message": "Question not found"}), 404

    return jsonify({
        "question_id": question.question_id,
        "question_text": question.question_text,
        "section_id": question.section_id
    }), 200
