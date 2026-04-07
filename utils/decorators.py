from functools import wraps
from flask_jwt_extended import get_jwt_identity
from models.user_model import User
from flask import jsonify

def role_required(allowed_roles):
    def wrapper(fn):
        @wraps(fn)
        def decorator(*args, **kwargs):
            user_id = get_jwt_identity()
            user = User.query.get(user_id)
            if not user or not user.is_active:
                return jsonify({"error": "User inactive or not found"}), 403
            if user.role not in allowed_roles:
                return jsonify({"error": "Access forbidden"}), 403

            return fn(*args, **kwargs)
        return decorator
    return wrapper