from flask import Blueprint, jsonify
from models import SiteContent, Specialty

bp = Blueprint("content", __name__, url_prefix="/api")

DEFAULT_CONTENT = {
    "home": {
        "heroTitle": "CIA — AI-HOUSE",
        "heroSubtitle": "Tissemsilt University’s student community for technology, creativity and collaboration.",
        "intro": "We bring students together to learn, create projects and share ideas across six specialties.",
        "joinTitle": "Join our community",
        "joinText": "Bring your curiosity, build your skills and create something meaningful with us.",
    },
    "about": {
        "intro": "CIA is the AI-HOUSE student club of Tissemsilt University.",
        "history": "Our community connects students through practical projects, workshops and shared learning.",
        "vision": "A student community that turns curiosity into innovation.",
        "mission": "Learn together, create projects and connect students across six specialties.",
        "goals": ["Develop practical skills", "Build collaborative projects", "Share knowledge"],
        "values": ["Creativity", "Collaboration", "Curiosity"],
    },
    "contact": {
        "email": "club-ai@univ-tissemsilt.dz",
        "location": "AI-HOUSE, Tissemsilt University",
    },
    "stats": {"items": [{"value": "6", "label": "Specialties"}, {"value": "3", "label": "Vibe Coding days"}]},
    "achievements": {"items": [{"year": "2026", "title": "Three-day Vibe Coding course under AI-House, taught by president Mehloul Achraf."}]},
}

@bp.get("/content")
def get_content():
    rows = SiteContent.query.all()
    out = dict(DEFAULT_CONTENT)
    for r in rows:
        out[r.key] = r.value
    return jsonify(out)

@bp.get("/specialties")
def get_specialties():
    rows = Specialty.query.order_by(Specialty.sort).all()
    return jsonify([{"id": s.id, "slug": s.slug, "name": s.name, "description": s.description} for s in rows])
