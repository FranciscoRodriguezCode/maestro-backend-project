from .extensions import db

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String, unique=True, nullable=False)
    password_hash = db.Column(db.String(200))
    created_at = db.Column(db.DateTime, default=db.func.current_timestamp())
    role = db.Column(db.String, default="user")  # Default role is 'user'
    habits = db.relationship("Habit", back_populates="owner")

class Habit(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False)
    description = db.Column(db.Text, nullable=False)
    time_of_day = db.Column(db.String, nullable=True, default="forgot")  # e.g., "morning", "afternoon", "evening", "night", "forgot" option can be updated later.
    date = db.Column(db.Date, nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    owner = db.relationship("User", back_populates="habits")
