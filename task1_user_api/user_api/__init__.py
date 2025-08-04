from flask import Flask
from .routes import bp as user_bp
from .errors import register_error_handlers
from .settings import Config
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    app.register_blueprint(user_bp)
    register_error_handlers(app)

    return app
