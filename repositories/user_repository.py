from extensions import db
from models.user_model import User

class UserRepo:
    def __init__(self, username, password_hash, role, is_active):
        self.username = username
        self.password_hash = password_hash
        self.role = role
        self.is_active = is_active

    @classmethod
    def fetch_user(cls, user_id):
        return User.query.get(user_id)

    @classmethod
    def fetch_all_users(cls):
        return User.query.all()

    @classmethod
    def delete_user(cls, user_id):
        user = User.query.get(user_id)
        db.session.delete(user)
        db.session.commit()

    @classmethod
    def update_user(cls, user_id, username, password, role, is_active):
        User.query.filter_by(user_id=user_id).update({
            "username": username,
            "password_hash": password,
            "role": role,
            "is_active": is_active
        })
        db.session.commit()