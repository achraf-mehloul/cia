from functools import wraps
from flask import jsonify
from flask_jwt_extended import verify_jwt_in_request, get_jwt_identity
from models import User

def admin_required(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        verify_jwt_in_request()
        uid = get_jwt_identity()
        user = User.query.get(int(uid)) if uid else None
        if not user or not user.is_admin:
            return jsonify({"error": "Admin required"}), 403
        return fn(*args, **kwargs)
    return wrapper

def current_user():
    verify_jwt_in_request()
    uid = get_jwt_identity()
    return User.query.get(int(uid)) if uid else None
