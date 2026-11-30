from flask import Blueprint, jsonify
from models import GalleryImage

bp = Blueprint("gallery", __name__, url_prefix="/api")

@bp.get("/gallery")
def get_gallery():
    rows = GalleryImage.query.order_by(GalleryImage.sort).all()
    return jsonify([{
        "id": str(g.id),
        "title": g.title,
        "category": g.category,
        "src": g.image_url,
        "image_url": g.image_url,
        "media_type": g.media_type,
        "sort": g.sort,
    } for g in rows])
