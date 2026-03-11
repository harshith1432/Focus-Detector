from database import db
from flask_login import UserMixin
from datetime import datetime

class User(UserMixin, db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.now)

class ActivityLog(db.Model):
    __tablename__ = 'activity_logs'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    app_name = db.Column(db.String(255), nullable=False)
    category = db.Column(db.String(50), nullable=False) # productive, distracting, neutral
    start_time = db.Column(db.DateTime, nullable=False)
    end_time = db.Column(db.DateTime, nullable=False)
    duration = db.Column(db.Integer, nullable=False) # in seconds

class ProductivitySummary(db.Model):
    __tablename__ = 'productivity_summaries'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    date = db.Column(db.Date, nullable=False)
    productive_time = db.Column(db.Integer, default=0) # in seconds
    distracting_time = db.Column(db.Integer, default=0)
    idle_time = db.Column(db.Integer, default=0)
    focus_score = db.Column(db.Float, default=0.0)

class AppCategory(db.Model):
    __tablename__ = 'app_categories'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True) # Null for global defaults
    app_name = db.Column(db.String(255), nullable=False)
    category = db.Column(db.String(50), nullable=False)

    # Composite unique constraint so a user can't have duplicate settings for the same app
    __table_args__ = (
        db.UniqueConstraint('user_id', 'app_name', name='uq_user_app'),
    )
