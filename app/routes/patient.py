from flask import Blueprint, render_template, request, flash, redirect, url_for
from flask_login import login_required, current_user
from datetime import datetime, timedelta

from app.extensions import db
from app.models.patient import PatientProfile
from app.models.qr_token import QRToken
from app.services.qr_service import generate_token, generate_qr_code

patient_bp = Blueprint("patient", __name__)


@patient_bp.route("/")
def index():
    return render_template("index.html")


@patient_bp.route("/dashboard")
@login_required
def dashboard():
    profile = PatientProfile.query.filter_by(user_id=current_user.id).first()
    return render_template("dashboard.html", profile=profile)


@patient_bp.route("/profile", methods=["GET", "POST"])
@login_required
def profile():

    profile = PatientProfile.query.filter_by(
        user_id=current_user.id
    ).first()

    if request.method == "POST":

        age = request.form.get("age")
        blood_group = request.form.get("blood_group")
        allergies = request.form.get("allergies")
        medications = request.form.get("medications")
        emergency_contact = request.form.get("emergency_contact")
        medical_conditions = request.form.get("medical_conditions")

        if not profile:
            profile = PatientProfile(
                user_id=current_user.id
            )

        profile.age = age
        profile.blood_group = blood_group
        profile.allergies = allergies
        profile.medications = medications
        profile.emergency_contact = emergency_contact
        profile.medical_conditions = medical_conditions

        db.session.add(profile)
        db.session.commit()

        flash("Profile saved successfully", "success")

        return redirect(url_for("patient.profile"))

    return render_template(
        "patient/profile.html",
        profile=profile
    )


@patient_bp.route("/qr")
@login_required
def qr_page():

    token = generate_token()

    expiry_time = datetime.utcnow() + timedelta(hours=24)

    qr_record = QRToken(
        user_id=current_user.id,
        token=token,
        expires_at=expiry_time
    )

    db.session.add(qr_record)
    db.session.commit()

    emergency_url = request.host_url + "emergency/" + token

    qr_image = generate_qr_code(
        emergency_url,
        f"{token}.png"
    )

    return render_template(
        "patient/qr.html",
        qr_image=qr_image,
        token=token,
        expiry=expiry_time
    )
