from flask import Blueprint, render_template
from datetime import datetime

from app.models.qr_token import QRToken
from app.models.patient import PatientProfile

emergency_bp = Blueprint("emergency", __name__)


@emergency_bp.route("/emergency/<token>")
def emergency_view(token):

    qr_record = QRToken.query.filter_by(token=token).first()

    if not qr_record:
        return render_template(
            "emergency/invalid.html",
            message="Invalid QR code."
        )

    if qr_record.expires_at < datetime.utcnow():
        return render_template(
            "emergency/invalid.html",
            message="This QR code has expired."
        )

    profile = PatientProfile.query.filter_by(
        user_id=qr_record.user_id
    ).first()

    if not profile:
        return render_template(
            "emergency/invalid.html",
            message="No patient profile found."
        )

    return render_template(
        "emergency/view.html",
        profile=profile
    )
