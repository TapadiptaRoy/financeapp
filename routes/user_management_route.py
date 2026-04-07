from flask import Blueprint, request
from flask_jwt_extended import jwt_required
from utils.decorators import role_required
from services.user_service import UserService

users_blp = Blueprint("Operations related to user management", __name__)

class UserManagementRoute:
    @users_blp.route("/create-user", methods=["POST"])
    # @jwt_required()
    # @role_required(["admin"])
    def create_user():
        req = request.json
        username = req["username"]
        password = req["password"]
        role = req["role"]
        is_active = req["is_active"]
        return UserService.create_user(username, password, role, is_active)

    @users_blp.route("/fetch-user/<int:user_id>", methods=["GET"])
    # @jwt_required()
    # @role_required(["admin"])
    def fetch_user(user_id):
        return UserService.fetch_user(user_id)

    @users_blp.route("/fetch-all-users", methods=["GET"])
    # @jwt_required()
    # @role_required(["admin"])
    def fetch_all_users():
        return UserService.fetch_all_users()

    @users_blp.route("/delete-user/<int:user_id>", methods=["DELETE"])
    # @jwt_required()
    # @role_required(["admin"])
    def delete_user(user_id):
        return UserService.delete_user(user_id)

    @users_blp.route("/update-user/<int:user_id>", methods=["PUT"])
    # @jwt_required()
    # @role_required(["admin"])
    def update_user(user_id):
        req = request.json
        username = req["username"]
        password = req["password"]
        role = req["role"]
        is_active = req["is_active"]
        return UserService.update_user(user_id, username, password, role, is_active)