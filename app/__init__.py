from flask import Flask
from app.config import Config
from app.extensions import db, login_manager, bcrypt
from app.i18n import get_locale, translate

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    login_manager.init_app(app)
    bcrypt.init_app(app)

    login_manager.login_view = "auth.login"
    login_manager.login_message = "messages.login_required"
    login_manager.login_message_category = "warning"

    from app.routes.auth import auth_bp
    from app.routes.patient import patient_bp
    from app.routes.emergency import emergency_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(patient_bp)
    app.register_blueprint(emergency_bp)

    @app.context_processor
    def inject_i18n():
        locale = get_locale()
        return {
            "_": translate,
            "current_locale": locale,
            "text_direction": "rtl" if locale in {"ar", "fa", "he", "ur"} else "ltr",
        }

    from app.models.user import User
    from app.models.patient import PatientProfile
    from app.models.qr_token import QRToken

    return app
