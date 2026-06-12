# 🏥 MediBridge — Emergency QR Health Card System

A Flask-based healthcare application that allows patients to create privacy-controlled emergency QR codes containing important medical information.

---

## 📌 Overview

MediBridge helps patients securely store essential medical information and generate QR codes that can be accessed during emergencies.

Patients control exactly what information is shared through privacy settings. Emergency responders can scan a QR code and instantly view only the approved medical details.

---

## ✨ Features

### 🔐 Authentication

* User Registration
* User Login
* Secure Password Hashing
* Session Management using Flask-Login

### 👤 Patient Profile

* Age
* Blood Group
* Allergies
* Medications
* Medical Conditions
* Emergency Contact

### 🔒 Privacy Controls

Patients can choose which information is visible when someone scans their emergency QR code.

### 📱 QR Generation

* Secure token generation
* QR code image creation
* Emergency access URL generation
* 24-hour QR expiry support

### 🚨 Emergency Access

* No login required
* Valid QR verification
* Expired QR handling
* Displays only approved medical information

---

## 🛠️ Technology Stack

| Layer          | Technology                           |
| -------------- | ------------------------------------ |
| Backend        | Python, Flask                        |
| Database       | MySQL, SQLAlchemy                    |
| Authentication | Flask-Login, Flask-Bcrypt            |
| Frontend       | HTML5, Bootstrap 5, CSS3, JavaScript |
| QR Generation  | qrcode[pil]                          |
| Deployment     | Gunicorn                             |

---

## 📂 Project Structure

```text
medibridge/
│
├── app/
│   ├── models/
│   │   ├── user.py
│   │   ├── patient.py
│   │   └── qr_token.py
│   │
│   ├── routes/
│   │   ├── auth.py
│   │   ├── patient.py
│   │   └── emergency.py
│   │
│   ├── services/
│   │   └── qr_service.py
│   │
│   ├── templates/
│   │   ├── auth/
│   │   ├── patient/
│   │   └── emergency/
│   │
│   ├── static/
│   │   ├── css/
│   │   ├── js/
│   │   └── qr_codes/
│   │
│   ├── config.py
│   ├── extensions.py
│   └── __init__.py
│
├── run.py
├── requirements.txt
├── .env.example
└── README.md
```

---

## 🚀 Installation

### Clone Repository

```bash
git clone <repository-url>
cd medibridge
```

### Create Virtual Environment

#### Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

#### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure Environment

Create a `.env` file:

```env
SECRET_KEY=medibridge-secret-key
DATABASE_URL=mysql+pymysql://medibridge_user:password@localhost/medibridge
```

### Run Application

```bash
python run.py
```

Open:

```text
http://127.0.0.1:5000
```

---

## 🔄 Application Flow

```text
Register
   ↓
Login
   ↓
Create Patient Profile
   ↓
Configure Privacy Settings
   ↓
Generate Emergency QR Code
   ↓
Emergency QR Scan
   ↓
Emergency Information Display
```

---

## 🔒 Privacy System

Patients can choose whether to share:

* Blood Group
* Allergies
* Medications
* Medical Conditions
* Emergency Contact

Only selected information is shown on the emergency page.

---

## 📱 QR Workflow

1. User generates a QR code.
2. System creates a secure token.
3. Token is stored in MySQL.
4. QR code links to emergency access page.
5. Emergency page validates token.
6. Approved medical information is displayed.

---

## 📦 Requirements

```text
Flask
Flask-SQLAlchemy
Flask-Login
Flask-Bcrypt
python-dotenv
PyMySQL
qrcode[pil]
Pillow
gunicorn
```

---

## 👥 Team Responsibilities

### Person 1

* Backend Development
* Database Design
* Authentication
* QR Generation
* Emergency Access Logic
* Privacy Controls

### Person 2

* UI/UX Design
* Frontend Development
* Responsive Design
* Styling
* Documentation

---

## 🔮 Future Enhancements

* Audit Logs
* QR Scan History
* Email Notifications
* QR Revocation
* Admin Dashboard
* Doctor Portal

---

## 📄 License

Academic / Educational Project
