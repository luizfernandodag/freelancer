import uuid

from sqlalchemy.orm import Session

from app.models.user_platform import UserPlatform
from app.repositories.platform_repositories import PlatformRepository
from app.repositories.user_platform_repository import UserPlatformRepository
from app.schemas.user_platform import UserPlatformCreate
from app.schemas.user_platform_dashboard import UserPlatformDashboardResponse


class UserPlatformService:
    def __init__(self, db: Session):
        self.user_platform_repository = UserPlatformRepository(db)
        self.platform_repository = PlatformRepository(db)

    def connect_platform(
        self,
        user_id: uuid.UUID,
        data: UserPlatformCreate,
    ) -> UserPlatform:
        existing = self.user_platform_repository.get_by_user_and_platform(
            user_id=user_id,
            platform_id=data.platform_id,
        )

        if existing and existing.is_connected:
            raise ValueError("User already connected to this platform")

        if existing and not existing.is_connected:
            existing.is_connected = True
            existing.credentials = data.credentials
            self.user_platform_repository.db.commit()
            self.user_platform_repository.db.refresh(existing)
            return existing

        return self.user_platform_repository.create(
            user_id=user_id,
            platform_id=data.platform_id,
            credentials=data.credentials,
        )

    def list_user_platform_dashboard(
        self,
        user_id: uuid.UUID,
    ) -> list[UserPlatformDashboardResponse]:
        platforms = self.platform_repository.list_active()
        user_platforms = self.user_platform_repository.list_by_user(user_id)

        connected_platform_ids = {
            item.platform_id
            for item in user_platforms
            if item.is_connected
        }

        return [
            UserPlatformDashboardResponse(
                platform_id=platform.id,
                name=platform.name,
                slug=platform.slug,
                connected=platform.id in connected_platform_ids,
            )
            for platform in platforms
        ]

    def disconnect_platform(
        self,
        user_id: uuid.UUID,
        platform_id: uuid.UUID,
    ):
        result = self.user_platform_repository.disconnect(
            user_id=user_id,
            platform_id=platform_id,
        )

        if not result:
            raise ValueError("Connection not found")

        return result