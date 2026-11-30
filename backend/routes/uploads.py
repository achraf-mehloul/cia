import os
import uuid
from flask import Blueprint, request, jsonify, current_app, send_from_directory
from flask_jwt_extended import jwt_required

bp = Blueprint("uploads", __name__, url_prefix="/api/uploads")

ALLOWED_IMAGES = {"image/jpeg", "image/png", "image/webp"}
ALLOWED_PDF = {"application/pdf"}

@bp.post("/image")
@jwt_required()
def upload_image():
    return _save(request.files.get("file"), "image", ALLOWED_IMAGES)

@bp.post("/document")
@jwt_required()
def upload_document():
    return _save(request.files.get("file"), "document", ALLOWED_PDF | ALLOWED_IMAGES)

def _save(file, kind, allowed):
    if not file:
        return jsonify({"error": "No file"}), 400
    if file.mimetype not in allowed:
        return jsonify({"error": f"Invalid type {file.mimetype}"}), 400
    ext = file.filename.rsplit(".", 1)[-1].lower() if "." in file.filename else "bin"
    name = f"{uuid.uuid4().hex}.{ext}"
    folder = current_app.config["UPLOAD_FOLDER"] / kind
    folder.mkdir(parents=True, exist_ok=True)
    file.save(folder / name)
    return jsonify({"path": f"/uploads/{kind}/{name}"}), 201

@bp.get("/<kind>/<name>")
def serve(kind, name):
    folder = current_app.config["UPLOAD_FOLDER"] / kind
    return send_from_directory(folder, name)
