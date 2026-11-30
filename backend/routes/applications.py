from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import db, Application

bp = Blueprint("applications", __name__, url_prefix="/api")

@bp.get("/applications/me")
@jwt_required()
def my_application():
    uid = int(get_jwt_identity())
    app_row = Application.query.filter_by(user_id=uid).order_by(Application.created_at.desc()).first()
    if not app_row:
        return jsonify(None)
    return jsonify({
        "id": app_row.id,
        "specialties": app_row.specialties,
        "experience": app_row.experience,
        "status": app_row.status,
        "certificate_path": app_row.certificate_path,
        "photo_path": app_row.photo_path,
    })

@bp.post("/applications")
@jwt_required()
def create_application():
    uid = int(get_jwt_identity())
    d = request.get_json() or {}
    app_row = Application(
        user_id=uid,
        specialties=d.get("specialties", []),
        experience=(d.get("experience") or "")[:3000],
        certificate_path=d.get("certificate_path"),
        photo_path=d.get("photo_path"),
    )
    db.session.add(app_row)
    db.session.commit()
    return jsonify({"id": app_row.id, "status": app_row.status}), 201
