import uuid

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.user_platform import UserPlatform


class UserPlatformRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_user_and_platform(
        self,
        user_id: uuid.UUID,
        platform_id: uuid.UUID,
    ) -> UserPlatform | None:
        result = self.db.execute(
            select(UserPlatform).where(
                UserPlatform.user_id == user_id,
                UserPlatform.platform_id == platform_id,
            )
        )
        return result.scalars().first()

    def create(
        self,
        user_id: uuid.UUID,
        platform_id: uuid.UUID,
        credentials: str | None = None,
    ) -> UserPlatform:
        user_platform = UserPlatform(
            user_id=user_id,
            platform_id=platform_id,
            is_connected=True,
            credentials=credentials,
        )
        self.db.add(user_platform)
        self.db.commit()
        self.db.refresh(user_platform)
        return user_platform
    def list_by_user(self, user_id: uuid.UUID) -> list[UserPlatform]:
        result = self.db.execute(
            select(UserPlatform).where(UserPlatform.user_id == user_id)
        )
        return list(result.scalars().all())

    def disconnect(self, user_id: uuid.UUID, platform_id: uuid.UUID):
        user_platform = self.get_by_user_and_platform(user_id, platform_id)

        if not user_platform:
            return None

        user_platform.is_connected = False
        self.db.commit()
        self.db.refresh(user_platform)

        return user_platform



