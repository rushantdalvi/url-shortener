import os

# Base Directory
BASE_DIR = os.path.abspath(os.path.dirname(__file__))


# Configuration Class
class Config:
    """
    Base configuration for the Flask URL Shortener application.
    """

    # Flask
    SECRET_KEY = os.environ.get(
        "SECRET_KEY",
        "3d95f1f2d3d7d2cfb0f2f9a77f2d1e2d8c6f3b1a9e4d7c8f5a2b6c9d1e3f4a7b"
    )

    # Database
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        "DATABASE_URL",
        f"sqlite:///{os.path.join(BASE_DIR, 'database.db')}"
    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Application
    APP_NAME = "Flask URL Shortener"

    # Change this when deploying
    BASE_URL = os.environ.get(
        "BASE_URL",
        "http://127.0.0.1:5000"
    )

    # QR Code Settings
    QR_FOLDER = os.path.join(
        BASE_DIR,
        "static",
        "qr"
    )

    QR_BOX_SIZE = 10
    QR_BORDER = 4
    QR_FILL_COLOR = "black"
    QR_BACK_COLOR = "white"

    # Short URL Settings
    DEFAULT_SHORT_CODE_LENGTH = 6
    MAX_SHORT_CODE_LENGTH = 30
    MIN_SHORT_CODE_LENGTH = 3

    # Upload Limits
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16 MB

    # Session
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"

    # Enable in production with HTTPS
    SESSION_COOKIE_SECURE = False

    # Logging
    LOG_LEVEL = "INFO"

    # Pagination (Future Dashboard Support)
    URLS_PER_PAGE = 10

    # Analytics (Future Feature)
    ENABLE_ANALYTICS = True

    # URL Expiration (Future Feature)
    ENABLE_EXPIRATION = False
    DEFAULT_EXPIRATION_DAYS = 30

    # Development
    DEBUG = True
    TESTING = False


# Production Configuration
class ProductionConfig(Config):
    DEBUG = False
    SESSION_COOKIE_SECURE = True


# Development Configuration
class DevelopmentConfig(Config):
    DEBUG = True


# Testing Configuration
class TestingConfig(Config):
    TESTING = True
    DEBUG = False
    SQLALCHEMY_DATABASE_URI = "sqlite:///:memory:"