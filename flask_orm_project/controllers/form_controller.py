from flask import Blueprint, request, jsonify
from services.form_services import FormService

form_bp = Blueprint("form_bp", __name__)
form_service = FormService()

# Create a new form
@form_bp.route("/forms", methods=["POST"])
def create_form():
    data = request.json
    try:
        new_form = form_service.create_form(
            title=data.get("title"),
            description=data.get("description"),
            user_id=data.get("user_id")
        )
        return jsonify({
            "message": "Form created successfully",
            "form_id": new_form.form_id
        }), 201
    except ValueError as e:
        return jsonify({"error": str(e)}), 400
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# Get all forms
@form_bp.route("/forms", methods=["GET"])
def get_forms():
    forms = form_service.get_all_forms()
    if not forms:
        return jsonify({"message": "No forms found"}), 404
    return jsonify(forms), 200

# Get a form by ID
@form_bp.route("/forms/<int:form_id>", methods=["GET"])
def get_form_by_id(form_id):
    try:
        form = form_service.get_form_by_id(form_id)
        return jsonify(form), 200
    except ValueError as e:
        return jsonify({"error": str(e)}), 404

# Get forms by a specific user
@form_bp.route("/forms/user/<int:user_id>", methods=["GET"])
def get_forms_by_user(user_id):
    forms = form_service.get_forms_by_user(user_id)
    if not forms:
        return jsonify({"message": f"No forms found for user {user_id}"}), 404
    return jsonify(forms), 200
