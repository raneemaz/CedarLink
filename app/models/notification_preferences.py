from datetime import datetime, timezone

from app.extensions import db


def _utc_now_naive():
    """Naive UTC, matching this model's ``DateTime`` columns (never ``datetime.utcnow()``)."""
    return datetime.now(timezone.utc).replace(tzinfo=None)


class NotificationPreferences(db.Model):
    __tablename__ = "notification_preferences"

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False,
        unique=True,
    )

    # Category toggles ("what to notify me about")
    order_updates = db.Column(
        db.Boolean,
        nullable=False,
        default=True,
        server_default=db.true(),
    )

    promotions = db.Column(
        db.Boolean,
        nullable=False,
        default=False,
        server_default=db.false(),
    )

    # Channel toggles ("how to reach me")
    email = db.Column(
        db.Boolean,
        nullable=False,
        default=True,
        server_default=db.true(),
    )

    in_app = db.Column(
        db.Boolean,
        nullable=False,
        default=True,
        server_default=db.true(),
    )

    created_at = db.Column(
        db.DateTime,
        default=_utc_now_naive,
        nullable=False,
    )

    updated_at = db.Column(
        db.DateTime,
        default=_utc_now_naive,
        onupdate=_utc_now_naive,
        nullable=False,
    )

    user = db.relationship(
        "User",
        back_populates="notification_preferences",
    )
