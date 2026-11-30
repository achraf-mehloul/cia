from flask import Flask, jsonify, send_from_directory, current_app
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from werkzeug.security import generate_password_hash, check_password_hash
from config import Config
from models import db, Specialty, SiteContent, User, Profile
from routes import auth, content, team, gallery, contact, applications, profile as profile_routes, uploads


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    CORS(app, supports_credentials=True, origins="*")
    db.init_app(app)
    JWTManager(app)
    app.register_blueprint(auth.bp)
    app.register_blueprint(content.bp)
    app.register_blueprint(team.bp)
    app.register_blueprint(gallery.bp)
    app.register_blueprint(contact.bp)
    app.register_blueprint(applications.bp)
    app.register_blueprint(profile_routes.bp)
    app.register_blueprint(uploads.bp)

    @app.get("/api/health")
    def health():
        return jsonify({"ok": True})

    @app.get("/uploads/<path:filename>")
    def serve_uploads(filename):
        return send_from_directory(current_app.config["UPLOAD_FOLDER"], filename)

    with app.app_context():
        db.create_all()
        _seed_specialties()
        _seed_fixed_admin(app)
    return app


def _seed_specialties():
    if Specialty.query.count() == 0:
        seeds = [
            ("software", "Software Development", "Build useful applications and digital products."),
            ("cs-network", "CS / Network", "Explore computing, systems and connected networks."),
            ("3d-marketing", "3D Design / Digital Marketing", "Create digital experiences and reach new audiences."),
            ("drones", "Drones / Aerospace", "Explore flight, engineering and aerospace projects."),
            ("media", "Media / Creative Design", "Tell stories through visual media and design."),
            ("events", "Events / Communication", "Bring our community together."),
        ]
        for i, (slug, name, desc) in enumerate(seeds):
            db.session.add(Specialty(slug=slug, name=name, description=desc, sort=i))
        db.session.commit()


def _seed_fixed_admin(app):
    admin_email = (app.config.get("ADMIN_EMAIL") or "").strip().lower()
    admin_password = app.config.get("ADMIN_PASSWORD") or ""
    if not admin_email or not admin_password:
        return
    existing = User.query.filter_by(email=admin_email).first()
    if existing:
        existing.is_admin = True
        try:
            if not check_password_hash(existing.password_hash, admin_password):
                existing.password_hash = generate_password_hash(admin_password)
        except Exception:
            existing.password_hash = generate_password_hash(admin_password)
        db.session.commit()
        return
    admin = User(email=admin_email, password_hash=generate_password_hash(admin_password), is_admin=True)
    db.session.add(admin)
    db.session.flush()
    db.session.add(Profile(user_id=admin.id, first_name="Club", last_name="Admin"))
    db.session.commit()


if __name__ == "__main__":
    create_app().run(host="0.0.0.0", port=5000, debug=True)
