from flask import Blueprint, g, request
from app.auth import jwt_required
from . import models
from .extensions import db

users_bp = Blueprint('users', __name__)

@users_bp.route("/users/me", methods=["GET"])
@jwt_required
def get_my_profile():
    user_id = g.current_user_id
    user = models.User.query.get(user_id)
    if not user:
        return {"error": {
            "code": "user_not_found",
            "message": "User not found"
            }}, 404
    return { 
        "id": user.id,
        "username": user.username,
        "created_at": user.created_at.isoformat()
        }, 200


@users_bp.route("/users/me", methods=["PATCH"])
@jwt_required
def update_my_profile():
    user_id = g.current_user_id
    user = models.User.query.get(user_id)
    if not user:
        return {"error": {
            "code": "user_not_found",
            "message": "User not found"
            }}, 404
    
    data = request.get_json()
    if not data:
        return {"error": {
            "code": "validation_error",
            "message": "Request body must be valid JSON"
            }}, 400
    
    username = data.get("username")
    if not username:
        return {"error": {
            "code": "validation_error",
            "message": "Username is required"
            }}, 400

    if len(username) < 5 or len(username) > 30:
        return {"error": {
            "code": "validation_error",
            "message": "Username must be between 5 and 30 characters"
            }}, 400

    # Check if the new username is already taken by another user
    existing_user = models.User.query.filter_by(username=username).first()
    if existing_user and existing_user.id != user_id:
        return {"error": {
            "code": "username_taken",
            "message": "Username is already taken"
            }}, 409

    user.username = username
    db.session.commit()

    return { 
        "id": user.id,
        "username": user.username,
        "created_at": user.created_at.isoformat()
        }, 200