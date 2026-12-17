
from flask import Flask

from config import Config
from extensions import db, login_manager, migrate, mail, csrf


def create_app():
    app = Flask(__name__)

    # Load configuration
    app.config.from_object(Config)

    # Initialize extensions
    db.init_app(app)
    login_manager.init_app(app)
    migrate.init_app(app, db)
    mail.init_app(app)
    csrf.init_app(app)

    # Login configuration
    login_manager.login_view = "auth.login"
    login_manager.login_message = "Please log in to access this page."
    login_manager.login_message_category = "warning"

    # Import models
    from app.models import User

    # Load logged-in user
    @login_manager.user_loader
    def load_user(user_id):
        return db.session.get(User, int(user_id))

    # Register authentication blueprint
    from app.blueprints.auth.routes import auth_bp
    app.register_blueprint(auth_bp, url_prefix="/auth")

    # Register client blueprint
    from app.blueprints.client.routes import client_bp
    app.register_blueprint(client_bp, url_prefix="/client")

    # Register freelancer blueprint
    from app.blueprints.freelancer.routes import freelancer_bp
    app.register_blueprint(freelancer_bp, url_prefix="/freelancer")

    return app
