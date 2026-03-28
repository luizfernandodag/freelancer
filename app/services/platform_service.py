from sqlalchemy.orm import Session

from app.models.platform import Platform
from app.repositories.platform_repositories import PlatformRepository



class PlatformService:
    def __init__(self, db: Session):
        self.platform_repository = PlatformRepository(db)

    def list_active_platforms(self) -> list[Platform]:
        return self.platform_repository.list_active()
