from datetime import datetime, timezone

from app.extensions import db


def _utc_now_naive():
    """Naive UTC, matching this model's ``DateTime`` columns (never ``datetime.utcnow()``)."""
    return datetime.now(timezone.utc).replace(tzinfo=None)


class Address(db.Model):
    __tablename__ = "addresses"
    __table_args__ = (
        db.Index("ix_addresses_user_id", "user_id"),
    )

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False
    )

    label = db.Column(
        db.String(50),
        nullable=False
    )

    recipient_name = db.Column(
        db.String(100),
        nullable=False
    )

    phone = db.Column(
        db.String(20),
        nullable=False
    )

    address_line = db.Column(
        db.String(255),
        nullable=False
    )

    city = db.Column(
        db.String(100),
        nullable=False
    )

    delivery_instructions = db.Column(
        db.String(500),
        nullable=True
    )

    is_default = db.Column(
        db.Boolean,
        nullable=False,
        default=False
    )

    # Optional map pin for the delivery address — same types and validation
    # as Store. Nullable: addresses saved before this feature have none and
    # must keep working. See docs/decisions/0018-location-and-distance-search.md.
    latitude = db.Column(db.Numeric(9, 6), nullable=True)
    longitude = db.Column(db.Numeric(9, 6), nullable=True)

    created_at = db.Column(
        db.DateTime,
        default=_utc_now_naive,
        nullable=False
    )

    updated_at = db.Column(
        db.DateTime,
        default=_utc_now_naive,
        onupdate=_utc_now_naive,
        nullable=False
    )

    user = db.relationship(
        "User",
        back_populates="addresses"
    )
