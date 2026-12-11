from flask import Blueprint, request, g
from app.models import Habit
from app.extensions import db
from app.auth import jwt_required
from datetime import datetime

habits_bp = Blueprint('habits', __name__)
MAX_PER_PAGE = 50

@habits_bp.route('/habits', methods=['POST'])
@jwt_required
def create_habit():
    data = request.get_json()
    if data is None:
        return {
            "error": {
                "code": "validation_error",
                "message": "request body must be valid JSON"
            }
        }, 400

    if 'name' not in data:
        return {
            "error": {
                "code": "validation_error",
                "message": "name is required"
            }
        }, 400
    if 'description' not in data:
        return {
            "error": {
                "code": "validation_error",
                "message": "description is required"
            }
        }, 400
    if 'date' not in data:
        return {
            "error": {
                "code": "validation_error",
                "message": "date is required"
            }
        }, 400
    
    try:
        habit_date = datetime.strptime(data['date'], "%Y-%m-%d").date()
    except ValueError:
        return {
            "error": {
                "code": "validation_error",
                "message": "date must be in YYYY-MM-DD format"
            }
        }, 400
    
    habit = Habit(
        name=data['name'],
        description=data['description'],
        date=habit_date,
        user_id=g.current_user_id,
        time_of_day=data.get('time_of_day', 'forgot')
    )
    db.session.add(habit)
    db.session.commit()
    return {
    "id": habit.id,
    "name": habit.name,
    "description": habit.description,
    "date": habit.date.isoformat(),
    "time_of_day": habit.time_of_day,
    "user_id": habit.user_id
}, 201

@habits_bp.route('/habits', methods=['GET'])
@jwt_required
def get_habits():

    page_str = request.args.get("page", "1")
    per_page_str = request.args.get("per_page", "15")

    try:
        page = int(page_str)
        per_page = int(per_page_str)
    except ValueError:
        return {
            "error": {
                "code": "validation_error",
                "message": "page and per_page must be integers"
            }
        }, 400

    if page < 1:
        return {
            "error": {
                "code": "validation_error",
                "message": "page must be greater than or equal to 1"
            }
        }, 400
    
    if per_page < 1 or per_page > MAX_PER_PAGE:
        return {
            "error": {
                "code": "validation_error",
                "message": f"per_page must be between 1 and {MAX_PER_PAGE}"
            }
        }, 400
    
    offset = (page - 1) * per_page

    habits = (
        Habit.query
        .filter_by(user_id=g.current_user_id)
        .order_by(Habit.id.asc())
        .offset(offset)
        .limit(per_page)
    )

    total = Habit.query.filter_by(user_id=g.current_user_id).count()

    if total == 0:
        pages = 0
    else:
        pages = (total + per_page - 1) // per_page

    return {
        "habits": [
            {
                "id": habit.id,
                "name": habit.name,
                "description": habit.description,
                "date": habit.date.isoformat(),
                "time_of_day": habit.time_of_day,
                "user_id": habit.user_id
            }
            for habit in habits
        ],
        "page": page,
        "per_page": per_page,
        "total": total,
        "pages": pages,
    }, 200

@habits_bp.route('/habits/<int:habit_id>', methods=['GET'])
@jwt_required
def get_habit(habit_id):
    habit = Habit.query.filter_by(id=habit_id).first()
    if not habit:
        return {
            "error": {
                "code": "not_found",
                "message": "habit not found"
            }
        }, 404
    if habit.user_id != g.current_user_id:
        return {
            "error": {
                "code": "forbidden",
                "message": "you cannot access this habit"
            }
        }, 403
    
    return {
        "id": habit.id,
        "name": habit.name,
        "description": habit.description,
        "date": habit.date.isoformat(),
        "time_of_day": habit.time_of_day,
        "user_id": habit.user_id
    }, 200

@habits_bp.route('/habits/<int:habit_id>', methods=['PUT'])
@jwt_required
def update_habit(habit_id):
    habit = Habit.query.filter_by(id=habit_id).first()
    if not habit:
        return {
            "error": {
                "code": "not_found",
                "message": "habit not found"
            }
        }, 404
    
    if habit.user_id != g.current_user_id:
            return {
                "error": {
                    "code": "forbidden",
                    "message": "you cannot access this habit"
                }
            }, 403

    data = request.get_json()
    if data is None:
        return {
            "error": {
                "code": "validation_error",
                "message": "request body must be valid JSON"
            }
        }, 400

    if 'name' in data:
        habit.name = data['name']
    if 'description' in data:
        habit.description = data['description']
    if 'date' in data:
        try:
            habit.date = datetime.strptime(data['date'], "%Y-%m-%d").date()
        except ValueError:
            return {
                "error": {
                    "code": "validation_error",
                    "message": "date must be in YYYY-MM-DD format"
                }
            }, 400
    if 'time_of_day' in data:
        habit.time_of_day = data['time_of_day']

    db.session.commit()
    return {
        "id": habit.id,
        "name": habit.name,
        "description": habit.description,
        "date": habit.date.isoformat(),
        "time_of_day": habit.time_of_day,
        "user_id": habit.user_id
    }, 200

@habits_bp.route('/habits/<int:habit_id>', methods=['DELETE'])
@jwt_required
def delete_habit(habit_id):
    habit = Habit.query.filter_by(id=habit_id).first()
    if not habit:
        return {
            "error": {
                "code": "not_found",
                "message": "habit not found"
            }
        }, 404

    if habit.user_id != g.current_user_id:
            return {
                "error": {
                    "code": "forbidden",
                    "message": "you cannot access this habit"
                }
            }, 403

    db.session.delete(habit)
    db.session.commit()
    return {"message": "Habit deleted successfully"}, 200