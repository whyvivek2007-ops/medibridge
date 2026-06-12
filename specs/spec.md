# MediBridge Specification

## Project Name

MediBridge – Emergency QR Health Card System

## Problem Statement

During medical emergencies, critical health information is often unavailable to first responders. This can delay treatment and increase medical risks.

MediBridge provides patients with a privacy-controlled QR code that allows emergency personnel to access essential medical information instantly.

---

## Objectives

* Provide secure emergency access to medical information.
* Allow patients to control what information is shared.
* Generate QR codes linked to patient records.
* Display emergency information without requiring login.
* Maintain user authentication and profile management.

---

## Functional Requirements

### User Authentication

* User Registration
* User Login
* User Logout
* Password Hashing

### Patient Profile

* Store Age
* Store Blood Group
* Store Allergies
* Store Medications
* Store Medical Conditions
* Store Emergency Contact

### Privacy Controls

* Share Blood Group
* Share Allergies
* Share Medications
* Share Medical Conditions
* Share Emergency Contact

### QR Generation

* Generate Secure Token
* Generate QR Code Image
* Create Emergency Access URL
* Store QR Token

### Emergency Access

* Validate Token
* Check Expiry
* Display Shared Information
* Handle Invalid QR Codes

---

## Non-Functional Requirements

* Secure Authentication
* Responsive UI
* Fast QR Generation
* MySQL Database Storage
* Easy Deployment

---

## Technology Stack

Backend:

* Python
* Flask

Database:

* MySQL
* SQLAlchemy

Frontend:

* HTML5
* Bootstrap 5
* CSS3
* JavaScript

Libraries:

* Flask-Login
* Flask-Bcrypt
* qrcode[pil]
* PyMySQL
