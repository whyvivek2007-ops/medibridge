from flask import Blueprint

emergency_bp = Blueprint("emergency", __name__)

@emergency_bp.route("/emergency/<token>")
def emergency_view(token):
    return f"Emergency QR token: {token}"
