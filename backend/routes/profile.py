from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import db, Profile

bp = Blueprint("profile", __name__, url_prefix="/api")

@bp.put("/profile")
@jwt_required()
def update_profile():
    uid = int(get_jwt_identity())
    p = Profile.query.filter_by(user_id=uid).first()
    if not p:
        return jsonify({"error": "Profile not found"}), 404
    d = request.get_json() or {}
    for field in ("first_name", "last_name", "date_of_birth", "major", "academic_year", "interests", "bio"):
        if field in d:
            setattr(p, field, d[field])
    db.session.commit()
    return jsonify({"ok": True})
