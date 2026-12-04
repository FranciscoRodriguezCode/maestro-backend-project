from flask import Blueprint, request
from app.models import User
from app.extensions import db
from werkzeug.security import check_password_hash, generate_password_hash

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/auth/register', methods=['POST'])
def register():
    data = request.get_json()
    if data is None:
        return {
            "error": {
                "code": "validation_error",
                "message": "request body must be valid JSON"
            }
         }, 400

    username = data.get('username')
    password = data.get('password')

    if not username:
        return {
            "error": {
                "code": "validation_error",
                "message": "username is required"
            }
        }, 400

    if len(username) < 5 or len(username) > 30:
        return {
            "error": {
                "code": "validation_error",
                "message": "username must be between 5 and 30 characters"
            }
        }, 400

    if not password:
        return {
            "error": {
                "code": "validation_error",
                "message": "password is required"
            }
        }, 400

    if len(password) < 12 or len(password) > 30:
        return {
            "error": {
                "code": "validation_error",
                "message": "password must be between 12 and 30 characters"
            }
        }, 400

    # Check if user already exists
    if User.query.filter_by(username=username).first():
        return {
            "error": {
                "code": "username_taken",
                "message": "username is already taken"
            }
        }, 409

    # Create new user
    hashed_password = generate_password_hash(password)
    new_user = User(username=username, password_hash=hashed_password)
    db.session.add(new_user)
    db.session.commit()

    return {
        "id": new_user.id,
        "username": new_user.username
    }, 201

@auth_bp.route('/auth/login', methods=['POST'])
def login():
    data = request.get_json()
    if data is None:
        return {
            "error": {
                "code": "validation_error",
                "message": "request body must be valid JSON"
            }
         }, 400

    username = data.get('username')
    password = data.get('password')

    if not username or not password:
        return {
            "error": {
                "code": "validation_error",
                "message": "username and password are required"
            }
        }, 400

    user = User.query.filter_by(username=username).first()

    if user is None or not check_password_hash(user.password_hash, password):
        return {
            "error": {
                "code": "invalid_credentials",
                "message": "invalid username or password"
            }
        }, 401

    return {
        "id": user.id,
        "username": user.username
    }, 200