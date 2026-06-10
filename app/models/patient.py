from app.extensions import db

class PatientProfile(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(db.Integer, nullable=False)

    age = db.Column(db.Integer)

    blood_group = db.Column(db.String(10))

    allergies = db.Column(db.Text)

    medications = db.Column(db.Text)

    emergency_contact = db.Column(db.String(20))

    medical_conditions = db.Column(db.Text)
