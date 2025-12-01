from flask import Blueprint, request, jsonify
from services.user_services import UserService

user_bp = Blueprint("user_bp", __name__)

# Create a single service object
user_service = UserService()  

# CREATE USER
@user_bp.route("/users", methods=["POST"])
def create_user():
    data = request.json
    try:
        new_user = user_service.create_user(
            user_name=data.get("user_name"),
            email=data.get("email"),
            role=data.get("role")
        )
        return jsonify({"message": "User created successfully", "user_id": new_user.user_id}), 201
    except ValueError as e:
        return jsonify({"error": str(e)}), 400

# GET ALL USERS
@user_bp.route("/users", methods=["GET"])
def get_users():
    users = user_service.get_all_users()
    if not users:
        return jsonify({"message": "No users found"}), 404

    output = [
        {"id": u.user_id, "name": u.user_name, "email": u.email, "role": u.role}
        for u in users
    ]
    return jsonify(output), 200

# GET USER BY ID
@user_bp.route("/users/<int:user_id>", methods=["GET"])
def get_user(user_id):
    try:
        user = user_service.get_user_by_id(user_id)
        return jsonify({
            "user_id": user.user_id,
            "user_name": user.user_name,
            "email": user.email,
            "role": user.role
        }), 200
    except ValueError as e:
        return jsonify({"error": str(e)}), 404
