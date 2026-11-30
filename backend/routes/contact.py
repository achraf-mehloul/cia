from flask import Blueprint, request, jsonify
from models import db, ContactMessage

bp = Blueprint("contact", __name__, url_prefix="/api")

@bp.post("/contact")
def submit_contact():
    d = request.get_json() or {}
    name = (d.get("name") or "").strip()
    email = (d.get("email") or "").strip()
    message = (d.get("message") or "").strip()
    if not name or not email or not message:
        return jsonify({"error": "name, email, message required"}), 400
    msg = ContactMessage(name=name, email=email, subject=(d.get("subject") or "")[:200], message=message[:2000])
    db.session.add(msg)
    db.session.commit()
    return jsonify({"ok": True, "id": msg.id}), 201
