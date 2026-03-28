from sqlalchemy.orm import Session

from sqlalchemy import select

from app.models.platform import Platform
import uuid

class PlatformRepository:
    def __init__(self, db: Session):
        self.db = db

    def list_active(self) -> list[Platform]:
        result = self.db.execute(
            select(Platform)
            .where(Platform.is_active == True)
            .order_by(Platform.name.asc())
        )
        return list(result.scalars().all())

    def get_by_id(self, platform_id: uuid.UUID) -> Platform | None:
        result = self.db.execute(
            select(Platform).where(Platform.id == platform_id)
        )
        return result.scalars().first()


'''   def list_active(self) -> list[Platform]:
        return cast(
            list[Platform],
            self.db.query(Platform)
            .filter(Platform.is_active == True)
            .order_by(Platform.name.asc())
            .all(),
        )'''
