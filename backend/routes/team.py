from flask import Blueprint, jsonify
from models import TeamMember

bp = Blueprint("team", __name__, url_prefix="/api")

@bp.get("/team")
def get_team():
    rows = TeamMember.query.order_by(TeamMember.sort).all()
    out = []
    for m in rows:
        out.append({
            "id": str(m.id),
            "full_name": m.full_name,
            "position": m.position,
            "category": m.category,
            "bio": m.bio,
            "photo": m.photo_url,
            "photo_url": m.photo_url,
            "featured": m.featured,
            "specialty_id": m.specialty_id,
            "sort": m.sort,
            "specialties": {"name": m.specialty.name} if m.specialty else None,
        })
    return jsonify(out)
