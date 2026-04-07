from flask import jsonify, make_response
from extensions import db
from repositories.user_repository import UserRepo
from models.user_model import User
from werkzeug.security import generate_password_hash

class UserService:

    @classmethod
    def create_user(cls, username, password, role, is_active):
        try:
            password_hash = cls.set_password(password)
            user_details = User(
                username=username,
                role=role,
                password_hash=password_hash,
                is_active=is_active
            )
            db.session.add(user_details)
            db.session.commit()

            return make_response(jsonify(message="User created successfully", status=True), 200)
        except Exception as ex:
            db.session.rollback()
            print(str(ex))
            return make_response(jsonify(message="User not created", status=False), 500)

    @classmethod
    def set_password(self, password):
        """Hashes the password and stores it."""
        password_hash = generate_password_hash(password)
        return password_hash

    @classmethod
    def fetch_user(cls, user_id):
        details = UserRepo.fetch_user(user_id)
        user_details = {
            "user_id": details.user_id,
            "username": details.username,
            "password_hash": details.password_hash,
            "role": details.role,
            "is_active": details.is_active
        }
        return make_response(jsonify(user_details=user_details, status=True), 200)

    @classmethod
    def fetch_all_users(cls):
        all_user_details = list()
        all_users = UserRepo.fetch_all_users()
        for user in all_users:
            user_details = {
                "user_id": user.user_id,
                "username": user.username,
                "password_hash": user.password_hash,
                "role": user.role,
                "is_active": user.is_active
            }
            all_user_details.append(user_details)
        return make_response(jsonify(all_user_details=all_user_details, status=True), 200)

    @classmethod
    def delete_user(cls, user_id):
        UserRepo.delete_user(user_id)
        return make_response(jsonify(message="User deleted successfully", status=True), 200)

    @classmethod
    def update_user(cls, user_id, username, password, role, is_active):
        UserRepo.update_user(user_id, username, password, role, is_active)
        return make_response(jsonify(message="User updated successfully", status=True), 200)

