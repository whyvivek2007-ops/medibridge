import secrets
import qrcode

def generate_token():
    return secrets.token_urlsafe(32)

def generate_qr(data, filename):
    img = qrcode.make(data)
    img.save(filename)
