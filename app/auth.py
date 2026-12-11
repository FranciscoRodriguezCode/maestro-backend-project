from flask import Blueprint, request, current_app, g
from app.models import User
from app.extensions import db
from werkzeug.security import check_password_hash, generate_password_hash
import jwt
from datetime import datetime, timedelta
from functools import wraps

auth_bp = Blueprint('auth', __name__)

def jwt_required(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        auth_header = request.headers.get("Authorization", "")
        if not auth_header.startswith("Bearer "):
            return {
                "error": {
                    "code": "authorization_missing",
                    "message": "Authorization header with Bearer token is required"
                }
            }, 401

        token = auth_header.split(" ", 1)[1].strip()

        try:
            payload = jwt.decode(token, current_app.config['JWT_SECRET_KEY'], algorithms=["HS256"])
        except jwt.ExpiredSignatureError:
            return {
                "error": {
                    "code": "token_expired",
                    "message": "token has expired, please log in again"
                }
            }, 401
        except jwt.InvalidTokenError:
            return {
                "error": {
                    "code": "invalid_token",
                    "message": "invalid token"
                }
            }, 401

        user_id = int(payload["sub"])

        g.current_user_id = user_id

        return fn(*args, **kwargs)
    return wrapper

        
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

    secret = current_app.config['JWT_SECRET_KEY']
    lifetime = current_app.config['JWT_LIFETIME_SECONDS']

    payload = {
        "sub": str(user.id),
        "role": user.role,
        "exp": datetime.utcnow() + timedelta(seconds=lifetime)
    }
    token = jwt.encode(payload, secret, algorithm="HS256")

    return {
        "access_token": token
    }, 200

@auth_bp.route("/auth/secure-ping")
@jwt_required
def secure_ping():
    return {"message": "pong", "user_id": g.current_user_id}, 200

@auth_bp.route("/auth/ping")
@jwt_required
def ping():
    user= User.query.get(g.current_user_id)
    if user is None:
        return {"error": {
            "code": "authentication_missing",
            "message": "authentication is needed"
            }}, 401

    if user.role  != "admin":
        return {"error": {
            "code": "forbidden",
            "message": "user does not have the required role"
            }}, 403
    else:
        return {"message": "pong"}, 200