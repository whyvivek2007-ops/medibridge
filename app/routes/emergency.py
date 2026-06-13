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
            message_key="messages.invalid_qr"
        )

    if qr_record.expires_at < datetime.utcnow():
        return render_template(
            "emergency/invalid.html",
            message_key="messages.expired_qr"
        )

    profile = PatientProfile.query.filter_by(
        user_id=qr_record.user_id
    ).first()

    if not profile:
        return render_template(
            "emergency/invalid.html",
            message_key="messages.no_patient_profile"
        )

    return render_template(
        "emergency/view.html",
        profile=profile
    )
