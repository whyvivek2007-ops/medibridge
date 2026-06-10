from flask import Flask
from app.config import Config
from app.extensions import db, login_manager, bcrypt

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    login_manager.init_app(app)
    bcrypt.init_app(app)

    login_manager.login_view = "auth.login"
    login_manager.login_message_category = "warning"

    from app.routes.auth import auth_bp
    from app.routes.patient import patient_bp
    from app.routes.emergency import emergency_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(patient_bp)
    app.register_blueprint(emergency_bp)

    from app.models.user import User
    from app.models.patient import PatientProfile
    from app.models.qr_token import QRToken

    return app
