from datetime import datetime
from flask_sqlalchemy import SQLAlchemy

# SQLAlchemy Instance
db = SQLAlchemy()


# URL Model
class URL(db.Model):
    """
    Stores shortened URLs and analytics.
    """

    __tablename__ = "urls"

    # Primary Key
    id = db.Column(
        db.Integer,
        primary_key=True
    )

    # Original URL
    original_url = db.Column(
        db.String(2048),
        nullable=False
    )

    # Unique Short Code
    short_code = db.Column(
        db.String(30),
        unique=True,
        nullable=False,
        index=True
    )

    # Click Counter
    clicks = db.Column(
        db.Integer,
        default=0,
        nullable=False
    )

    # QR Code Path
    qr_path = db.Column(
        db.String(255),
        nullable=True
    )

    # Created Time (Local System Time)
    created_at = db.Column(
        db.DateTime,
        default=datetime.now,
        nullable=False
    )

    # Last Clicked Time
    last_clicked = db.Column(
        db.DateTime,
        nullable=True
    )

    # Optional Fields
    title = db.Column(
        db.String(255),
        nullable=True
    )

    description = db.Column(
        db.String(500),
        nullable=True
    )

    is_active = db.Column(
        db.Boolean,
        default=True,
        nullable=False
    )

    # Helper Properties
    @property
    def total_clicks(self):
        return self.clicks

    @property
    def has_qr(self):
        return bool(self.qr_path)

    # Utility Methods
    def increment_clicks(self):
        """
        Increase click count and update
        the last visited timestamp.
        """
        self.clicks += 1
        self.last_clicked = datetime.now()

    def to_dict(self):
        return {
            "id": self.id,
            "original_url": self.original_url,
            "short_code": self.short_code,
            "clicks": self.clicks,
            "qr_path": self.qr_path,
            "created_at": (
                self.created_at.strftime("%d-%m-%Y %I:%M:%S %p")
                if self.created_at else None
            ),
            "last_clicked": (
                self.last_clicked.strftime("%d-%m-%Y %I:%M:%S %p")
                if self.last_clicked else None
            ),
            "title": self.title,
            "description": self.description,
            "is_active": self.is_active,
        }

    # String Representation
    def __repr__(self):
        return (
            f"<URL("
            f"id={self.id}, "
            f"short_code='{self.short_code}', "
            f"clicks={self.clicks})>"
        )