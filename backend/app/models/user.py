import uuid
from datetime import datetime

from sqlalchemy import (
    Boolean,
    DateTime,
    Index,
    String,
    Uuid,
    func,
    text
)

from sqlalchemy.orm import Mapped,mapped_column

from app.db.base import Base

class User(Base):

    __tablename__ = "users"

    id:Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )

    email:Mapped[str] = mapped_column(
        String(254),
        nullable=False
    )

    password_hash:Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    display_name:Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    is_active:Mapped[Boolean]=mapped_column(
        Boolean,
        nullable=False,
        default=True,
        server_default=text("true"),
    )

    last_login_at:Mapped[DateTime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
        onupdate=func.now(),
    )


Index(
    "uq_users_email_lower",
    func.lower(User.email),
    unique=True,
)