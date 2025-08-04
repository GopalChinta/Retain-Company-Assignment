import bcrypt
from models.user_model import get_all_users, get_user_by_id, create_user, update_user, delete_user
from schemas.user_schema import UserSchema
from flask import jsonify

user_schema = UserSchema()

def get_users():
    return [dict(u) for u in get_all_users()]

def get_user(user_id):
    user = get_user_by_id(user_id)
    return dict(user) if user else None

def create_new_user(data):
    errors = user_schema.validate(data)
    if errors:
        return jsonify(errors), 400
    hashed_password = bcrypt.hashpw(data["password"].encode("utf-8"), bcrypt.gensalt())
    create_user(data["name"], data["email"], hashed_password)
    return jsonify({"message": "User created"}), 201

def update_existing_user(user_id, data):
    update_user(user_id, data["name"], data["email"])
    return jsonify({"message": "User updated"}), 200

def delete_existing_user(user_id):
    delete_user(user_id)
    return jsonify({"message": "User deleted"}), 200
