# 🏥 MediBridge — QR Emergency Health Card System

> A Flask-based smart health card platform that lets patients generate privacy-controlled QR codes for instant emergency access to critical medical information.

---

## 📌 Overview

MediBridge bridges the gap between patient privacy and emergency medical readiness. Patients create a digital health profile, configure exactly what gets shared, and generate a QR code that any first responder or bystander can scan — no login required — to see only what the patient chose to expose.

Doctors get a structured portal to view history and add prescriptions. Every QR scan is logged in real time, giving patients full visibility into who accessed their data and when.

---

## ✨ Key Features

| Feature | Description |
|---|---|
| 🔐 Role-based Auth | Separate flows for Patients and Doctors |
| 📋 Patient Profile | Blood group, allergies, emergency contacts, critical conditions |
| 🔒 Data Privacy Toggle | Patients choose which fields appear on QR scan |
| ⏱️ Time-Limited QR | QR codes expire after a configurable window (default: 24h) |
| 📷 QR Code Generation | Auto-generated card downloadable as PNG |
| 🏥 Emergency View | Public page — no login needed, shows only approved fields |
| 🕵️ Scan Audit Log | Every QR scan records timestamp + IP for patient review |
| 📅 Visual Health Timeline | CSS-only timeline of medical visits |
| ⚠️ Allergy Conflict Warning | Flags prescriptions that conflict with known allergies |
| 👨‍⚕️ Doctor Dashboard | Search patients, view history, add diagnosis & prescriptions |

---

## 🗂️ Project Structure

```
medibridge/
├── app.py                  # Main Flask application & routes
├── config.py               # Config (DB URI, secret key, QR expiry)
├── requirements.txt
├── README.md
│
├── static/
│   ├── css/style.css       # Custom styles + health timeline CSS
│   ├── js/main.js          # Interactive UI (toggle, countdown, alerts)
│   └── qrcodes/            # Generated QR PNG files
│
├── templates/
│   ├── base.html           # Shared layout
│   ├── login.html
│   ├── register.html
│   ├── patient_dashboard.html
│   ├── patient_profile.html
│   ├── medical_records.html
│   ├── add_record.html
│   ├── qr_card.html        # QR display + expiry countdown
│   ├── doctor_dashboard.html
│   ├── scan_qr.html
│   ├── view_patient.html
│   └── emergency_view.html # Public QR landing page
│
└── database/
    └── medibridge.sql      # Schema + seed data
```

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python 3.10+, Flask, FastAPI (API layer) |
| Database | MySQL via PyMySQL / SQLAlchemy |
| Frontend | HTML5, CSS3, Bootstrap 5, Vanilla JS |
| QR Generation | `qrcode` Python library |
| Auth | Flask-Login + bcrypt password hashing |
| Deployment | Gunicorn + Render / Railway |

---

## 🗄️ Database Schema

```sql
-- Users (patients and doctors)
users (id, name, email, password_hash, role)

-- Extended patient profile
patients (id, user_id, age, gender, blood_group, allergies,
          emergency_contact, critical_conditions, qr_code,
          qr_expires_at)

-- Visibility toggles (which fields show on public QR scan)
patient_visibility (patient_id, show_blood_group, show_allergies,
                    show_emergency_contact, show_critical_conditions)

-- Doctor-added records
medical_records (id, patient_id, doctor_name, diagnosis,
                 prescription, visit_date, notes)

-- Audit: every QR scan
scan_logs (id, patient_id, scanned_at, ip_address, user_agent)
```

---

## 🚀 Getting Started

### Prerequisites
- Python 3.10+
- MySQL 8+ (or XAMPP/WAMP with phpMyAdmin)
- pip

### 1. Clone & Install

```bash
git clone https://github.com/your-org/medibridge.git
cd medibridge
pip install -r requirements.txt
```

### 2. Configure Database

```bash
# Import schema
mysql -u root -p < database/medibridge.sql
```

Edit `config.py`:
```python
SQLALCHEMY_DATABASE_URI = "mysql+pymysql://root:password@localhost/medibridge"
SECRET_KEY = "your-secret-key"
QR_EXPIRY_HOURS = 24          # Time-limited QR window
```

### 3. Run

```bash
# Development
flask run

# Production
gunicorn -w 4 -b 0.0.0.0:8000 app:app
```

Visit `http://localhost:5000`

---

## 🔄 User Flow

```
Register / Login
      ↓
Role-based Dashboard
      ├── Patient → Profile Setup → Privacy Toggles → Generate QR Card
      │                                                      ↓
      │                                          Download / Share QR
      │
      └── Doctor → Search Patient → View Timeline → Add Diagnosis
                                                          ↓
                                               Allergy Conflict Check

Anyone (no login) → Scan QR → Emergency View (approved fields only)
                                      ↓
                              Scan logged to audit trail
```

---

## 🔑 Unique Features (Deep Dive)

### ⏱️ Time-Limited QR
Each QR points to `/emergency/<token>`. The token is validated against `qr_expires_at` in the DB. Expired tokens show a friendly "QR Expired — ask patient to regenerate" page.

### 🔒 Privacy Toggles
Patients use checkboxes in their profile to set visibility per field. The emergency view query does a simple `JOIN` with `patient_visibility` and only renders toggled-on fields.

### 🕵️ Scan Audit Log
Every hit to `/emergency/<token>` triggers an `INSERT` into `scan_logs` with timestamp and IP. Patients see this in their dashboard as a table with relative timestamps ("2 hours ago").

### ⚠️ Allergy Conflict Warning
When a doctor saves a prescription, the backend compares the prescription string against the patient's allergy list (case-insensitive substring match). A yellow banner is shown in the UI if a conflict is detected — the record is still saved but flagged.

---

## 📦 requirements.txt

```
Flask==3.0.3
fastapi==0.111.0
uvicorn==0.30.1
SQLAlchemy==2.0.30
PyMySQL==1.1.1
Flask-Login==0.6.3
bcrypt==4.1.3
qrcode[pil]==7.4.2
python-dotenv==1.0.1
gunicorn==22.0.0
```

---

## 🤝 Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for branch strategy, commit style, and PR guidelines.

---

## 📄 License

MIT License — see [LICENSE](LICENSE) for details.

---

*Built for college hackathons and civic-tech sprints. PRs welcome.*
