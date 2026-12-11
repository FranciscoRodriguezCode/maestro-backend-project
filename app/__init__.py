from flask import Flask
from . import models
from .extensions import db, migrate
from .config import DevelopmentConfig, TestingConfig, ProductionConfig


def create_app(config_name=None):
    app = Flask(__name__)

    if config_name == 'development' or config_name is None:
        app.config.from_object(DevelopmentConfig)
        print("APP_NAME from config:", app.config['APP_NAME'])
    elif config_name == 'testing':
        app.config.from_object(TestingConfig)
    elif config_name == 'production':
        app.config.from_object(ProductionConfig)
    else:
        app.config.from_object(DevelopmentConfig)

    db.init_app(app)
    migrate.init_app(app, db)

    from .health import health_bp
    app.register_blueprint(health_bp)

    from .auth import auth_bp
    app.register_blueprint(auth_bp)

    from .users import users_bp
    app.register_blueprint(users_bp)

    from .habits import habits_bp
    app.register_blueprint(habits_bp)

    def handle_404(error):
        return {
            "error": {
                "code": "not_found",
                "message": "resource not found"
            }
        }, 404
    app.register_error_handler(404, handle_404)

    def handle_403(error):
        return {
            "error": {
                "code": "forbidden",
                "message": "you do not have permission to access this action"
            }
        }, 403
    app.register_error_handler(403, handle_403)

    return app