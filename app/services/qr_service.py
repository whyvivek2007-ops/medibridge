import os
import secrets
import qrcode

def generate_token():
    return secrets.token_urlsafe(32)

def generate_qr_code(data, filename):
    folder = "app/static/qr_codes"
    os.makedirs(folder, exist_ok=True)

    file_path = os.path.join(folder, filename)

    img = qrcode.make(data)
    img.save(file_path)

    return f"qr_codes/{filename}"
