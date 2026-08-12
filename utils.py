import os
import random
import string
import qrcode

from flask import current_app


# Short Code Generator
def generate_short_code(length=6):
    characters = string.ascii_letters + string.digits

    return "".join(
        random.choice(characters)
        for _ in range(length)
    )


# URL Normalizer
def normalize_url(url):
    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    return url


# QR Code Generator
def create_qr_code(data, filename):
    qr_folder = os.path.join(
        current_app.root_path,
        "static",
        "qr"
    )

    os.makedirs(qr_folder, exist_ok=True)

    image_path = os.path.join(
        qr_folder,
        f"{filename}.png"
    )

    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_M,
        box_size=10,
        border=4,
    )

    qr.add_data(data)
    qr.make(fit=True)

    image = qr.make_image(
        fill_color="black",
        back_color="white"
    )

    image.save(image_path)

    return f"static/qr/{filename}.png"


# Delete QR Code
def delete_qr_code(relative_path):
    if not relative_path:
        return

    full_path = os.path.join(
        current_app.root_path,
        relative_path
    )

    if os.path.exists(full_path):
        os.remove(full_path)


# Build Short URL
def build_short_url(short_code):
    return current_app.config["BASE_URL"].rstrip("/") + "/" + short_code


# Validate Alias
def valid_alias(alias):
    if not alias:
        return False

    allowed = string.ascii_letters + string.digits + "-_"

    if len(alias) < 3 or len(alias) > 30:
        return False

    return all(ch in allowed for ch in alias)



# Format Click Count
def format_clicks(clicks):
    if clicks >= 1_000_000:
        return f"{clicks / 1_000_000:.1f}M"

    if clicks >= 1_000:
        return f"{clicks / 1_000:.1f}K"

    return str(clicks)


# File Size
def get_file_size(relative_path):
    full_path = os.path.join(
        current_app.root_path,
        relative_path
    )

    if not os.path.exists(full_path):
        return 0

    return round(
        os.path.getsize(full_path) / 1024,
        2
    )