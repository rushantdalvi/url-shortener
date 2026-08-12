from datetime import datetime
import os

from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    flash
)

import validators

from config import Config
from models import db, URL
from utils import generate_short_code, create_qr_code

# Flask App
app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)

# Create Database
with app.app_context():
    db.create_all()

# Home
@app.route("/")
def index():
    return render_template("index.html")

# Shorten URL
@app.route("/shorten", methods=["POST"])
def shorten():

    original_url = request.form.get("url", "").strip()
    custom_alias = request.form.get("alias", "").strip()

    if not original_url:
        flash("Please enter a URL.", "danger")
        return redirect(url_for("index"))

    # Add protocol first
    if not original_url.startswith(("http://", "https://")):
        original_url = "https://" + original_url

    # Validate URL
    if not validators.url(original_url):
        flash("Please enter a valid URL.", "danger")
        return redirect(url_for("index"))

    # Custom Alias
    if custom_alias:

        if URL.query.filter_by(short_code=custom_alias).first():
            flash("Alias already exists.", "danger")
            return redirect(url_for("index"))

        short_code = custom_alias

    else:

        short_code = generate_short_code()

        while URL.query.filter_by(short_code=short_code).first():
            short_code = generate_short_code()

    # Save URL
    url = URL(
        original_url=original_url,
        short_code=short_code
    )

    db.session.add(url)
    db.session.commit()

    # Generate QR Code
    short_url = request.host_url + short_code

    qr_path = create_qr_code(
        short_url,
        short_code
    )

    url.qr_path = qr_path

    db.session.commit()

    flash("Short URL created successfully!", "success")

    return render_template(
        "index.html",
        short_url=short_url,
        qr_code=qr_path,
        original_url=original_url
    )

# Redirect URL
@app.route("/<short_code>")
def redirect_url(short_code):

    url = URL.query.filter_by(
        short_code=short_code
    ).first()

    if not url:
        return render_template("404.html"), 404

    # Update analytics
    url.increment_clicks()

    db.session.commit()

    return redirect(
        url.original_url,
        code=302
    )

# Dashboard
@app.route("/dashboard")
def dashboard():

    urls = URL.query.order_by(
        URL.created_at.desc()
    ).all()

    return render_template(
        "dashboard.html",
        urls=urls
    )

# Statistics
@app.route("/stats/<short_code>")
def stats(short_code):

    url = URL.query.filter_by(
        short_code=short_code
    ).first_or_404()

    short_url = request.host_url + short_code

    return render_template(
        "stats.html",
        url=url,
        short_url=short_url
    )

# Delete URL
@app.route("/delete/<short_code>", methods=["POST"])
def delete(short_code):

    url = URL.query.filter_by(
        short_code=short_code
    ).first()

    if not url:
        flash("URL not found.", "danger")
        return redirect(url_for("dashboard"))

    # Delete QR Image
    if url.qr_path:

        image_path = os.path.join(
            app.root_path,
            url.qr_path
        )

        if os.path.exists(image_path):
            os.remove(image_path)

    db.session.delete(url)
    db.session.commit()

    flash(
        "URL deleted successfully!",
        "success"
    )

    return redirect(url_for("dashboard"))

# Error Pages
@app.errorhandler(404)
def page_not_found(error):
    return render_template("404.html"), 404


@app.errorhandler(500)
def server_error(error):
    return render_template("500.html"), 500

# Run App
if __name__ == "__main__":

    app.run(
        debug=True,
        host="0.0.0.0",
        port=5000
    )