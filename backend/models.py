from datetime import datetime
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class User(db.Model):
    __tablename__ = "users"
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(255), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    is_admin = db.Column(db.Boolean, default=False, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    profile = db.relationship("Profile", backref="user", uselist=False, cascade="all, delete-orphan")

class Profile(db.Model):
    __tablename__ = "profiles"
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), unique=True, nullable=False)
    first_name = db.Column(db.String(60), default="")
    last_name = db.Column(db.String(60), default="")
    date_of_birth = db.Column(db.String(20), nullable=True)
    major = db.Column(db.String(100), nullable=True)
    academic_year = db.Column(db.String(50), nullable=True)
    interests = db.Column(db.String(300), nullable=True)
    bio = db.Column(db.String(600), nullable=True)
    id_front_path = db.Column(db.String(255), nullable=True)
    id_back_path = db.Column(db.String(255), nullable=True)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class Specialty(db.Model):
    __tablename__ = "specialties"
    id = db.Column(db.Integer, primary_key=True)
    slug = db.Column(db.String(50), unique=True, nullable=False)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.String(300), default="")
    sort = db.Column(db.Integer, default=0)

class TeamMember(db.Model):
    __tablename__ = "team_members"
    id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.String(120), default="")
    position = db.Column(db.String(120), default="")
    category = db.Column(db.String(30), default="members")  # executive_board | team_leaders | members
    bio = db.Column(db.String(600), default="")
    photo_url = db.Column(db.String(255), nullable=True)
    featured = db.Column(db.Boolean, default=False)
    sort = db.Column(db.Integer, default=0)
    specialty_id = db.Column(db.Integer, db.ForeignKey("specialties.id"), nullable=True)
    specialty = db.relationship("Specialty")

class GalleryImage(db.Model):
    __tablename__ = "gallery_images"
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(150), default="")
    category = db.Column(db.String(50), default="Events")
    image_url = db.Column(db.String(255), nullable=False)
    media_type = db.Column(db.String(20), default="image")  # image | video
    sort = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Application(db.Model):
    __tablename__ = "applications"
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    certificate_path = db.Column(db.String(255), nullable=True)
    photo_path = db.Column(db.String(255), nullable=True)
    specialties = db.Column(db.JSON, default=list)  # ["software", "media"]
    experience = db.Column(db.Text, default="")
    status = db.Column(db.String(20), default="pending")  # pending | accepted | rejected
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    reviewed_at = db.Column(db.DateTime, nullable=True)

class ApplicationNote(db.Model):
    __tablename__ = "application_notes"
    id = db.Column(db.Integer, primary_key=True)
    application_id = db.Column(db.Integer, db.ForeignKey("applications.id"), nullable=False)
    author_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    note = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class ContactMessage(db.Model):
    __tablename__ = "contact_messages"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(255), nullable=False)
    subject = db.Column(db.String(200), default="")
    message = db.Column(db.Text, nullable=False)
    is_read = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class SiteContent(db.Model):
    __tablename__ = "site_content"
    key = db.Column(db.String(50), primary_key=True)
    value = db.Column(db.JSON, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
