from flask import Blueprint, request, jsonify, current_app
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from werkzeug.security import generate_password_hash, check_password_hash
from models import db, User, Profile

bp = Blueprint("auth", __name__, url_prefix="/api/auth")


def _is_fixed_admin(email: str) -> bool:
    """True فقط إذا الإيميل == ADMIN_EMAIL فـ .env"""
    admin_email = (current_app.config.get("ADMIN_EMAIL") or "").strip().lower()
    return bool(admin_email) and email == admin_email


@bp.post("/register")
def register():
    data = request.get_json() or {}
    email = (data.get("email") or "").strip().lower()
    password = data.get("password") or ""

    if not email or not password or len(password) < 8:
        return jsonify({"error": "Email and password (8+ chars) required"}), 400

    if User.query.filter_by(email=email).first():
        return jsonify({"error": "Email already registered"}), 409

    # 🔒 ADMIN فقط إذا الإيميل مطابق لـ .env
    is_admin = _is_fixed_admin(email)

    # إذا كان أدمن، فرض الباسورد الثابت (تجنب أي تلاعب)
    if is_admin:
        password = current_app.config.get("ADMIN_PASSWORD") or password

    user = User(
        email=email,
        password_hash=generate_password_hash(password),
        is_admin=is_admin,
    )
    db.session.add(user)
    db.session.flush()

    profile = Profile(
        user_id=user.id,
        first_name=data.get("first_name", ""),
        last_name=data.get("last_name", ""),
        date_of_birth=data.get("date_of_birth"),
        major=data.get("major"),
        academic_year=data.get("academic_year"),
        interests=data.get("interests"),
        bio=data.get("bio"),
    )
    db.session.add(profile)
    db.session.commit()

    token = create_access_token(identity=str(user.id))
    return jsonify({"token": token, "user": _user_dict(user)}), 201


@bp.post("/login")
def login():
    data = request.get_json() or {}
    email = (data.get("email") or "").strip().lower()
    password = data.get("password") or ""

    user = User.query.filter_by(email=email).first()
    if not user or not check_password_hash(user.password_hash, password):
        return jsonify({"error": "Invalid credentials"}), 401

    token = create_access_token(identity=str(user.id))
    return jsonify({"token": token, "user": _user_dict(user)})


@bp.get("/me")
@jwt_required()
def me():
    user = User.query.get(int(get_jwt_identity()))
    if not user:
        return jsonify({"error": "Not found"}), 404
    return jsonify(_user_dict(user))


def _user_dict(user):
    p = user.profile
    return {
        "id": user.id,
        "email": user.email,
        "is_admin": user.is_admin,
        "profile": {
            "first_name": p.first_name if p else "",
            "last_name": p.last_name if p else "",
            "date_of_birth": p.date_of_birth if p else None,
            "major": p.major if p else None,
            "academic_year": p.academic_year if p else None,
            "interests": p.interests if p else None,
            "bio": p.bio if p else None,
        } if p else None,
    }
