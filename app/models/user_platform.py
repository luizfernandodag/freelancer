import uuid

from sqlalchemy import Boolean, ForeignKey, String
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base, TimestampMixin, UUIDMixin


class UserPlatform(UUIDMixin, TimestampMixin, Base):
    __tablename__ = "user_platforms"

    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("users.id"),
        nullable=False,
    )

    platform_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("platforms.id"),
        nullable=False,
    )

    is_connected: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)

    credentials: Mapped[str | None] = mapped_column(String, nullable=True)
