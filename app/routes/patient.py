from flask import Blueprint

patient_bp = Blueprint("patient", __name__)

@patient_bp.route("/")
def index():
    return "MediBridge home working"

@patient_bp.route("/dashboard")
def dashboard():
    return "Dashboard working"

@patient_bp.route("/profile")
def profile():
    return "Profile page working"

@patient_bp.route("/qr")
def qr():
    return "QR page working"
