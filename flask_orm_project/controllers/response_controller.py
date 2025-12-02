from flask import Blueprint, request, jsonify
from services.response_services import ResponseService


response_bp = Blueprint("response_bp", __name__)
response_service = ResponseService()  

# SUBMIT RESPONSE
@response_bp.route("/responses", methods=["POST"])
def create_response():
    data = request.json
    try:
        new_response = response_service.create_response(
            response_value=data.get("response_value"),
            user_id=data.get("user_id"),
            question_id=data.get("question_id"),
            question_text=data.get("question_text")
        )
        return jsonify({
            "message": "Response submitted successfully",
            "response_id": new_response.response_id
        }), 201

    except ValueError as e:
        return jsonify({"error": str(e)}), 400

# GET RESPONSES FOR QUESTION WITH FULL INFO
@response_bp.route("/responses/question/<int:question_id>", methods=["GET"])
def get_responses_by_question(question_id):
    try:
        responses = response_service.get_responses_by_question(question_id)

        if not responses:
            return jsonify({
                "message": "No responses found for this question",
                "responses": []
            }), 404

        output = [
            {
                "response_id": r.response_id,
                "response_value": r.response_value,
                "user_id": r.user_id,
                "question_id": r.question_id,
                "user_name": r.user_name,
                "question_text": r.question_text  
            }
            for r in responses
        ]

        return jsonify(output), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500

