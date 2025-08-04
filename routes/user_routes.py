from flask import Blueprint, request, jsonify
from services.user_service import (
    get_users, get_user, create_new_user, update_existing_user, delete_existing_user
)

user_bp = Blueprint('user_bp', __name__)

@user_bp.route("/", methods=["GET"])
def health_check():
    return {"status": "ok"}

@user_bp.route("/users", methods=["GET"])
def get_all_users():
    return jsonify(get_users())

@user_bp.route("/user/<int:user_id>", methods=["GET"])
def get_user_by_id(user_id):
    user = get_user(user_id)
    if not user:
        return jsonify({"error": "User not found"}), 404
    return jsonify(user)

@user_bp.route("/users", methods=["POST"])
def create_user():
    data = request.get_json()
    return create_new_user(data)

@user_bp.route("/user/<int:user_id>", methods=["PUT"])
def update_user(user_id):
    data = request.get_json()
    return update_existing_user(user_id, data)

@user_bp.route("/user/<int:user_id>", methods=["DELETE"])
def delete_user(user_id):
    return delete_existing_user(user_id)
