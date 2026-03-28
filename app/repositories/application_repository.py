import uuid

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.application import Application


class ApplicationRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_user_and_project(
        self,
        user_id: uuid.UUID,
        project_id: uuid.UUID,
    ) -> Application | None:
        result = self.db.execute(
            select(Application).where(
                Application.user_id == user_id,
                Application.project_id == project_id,
            )
        )
        return result.scalars().first()

    def create(
        self,
        user_id: uuid.UUID,
        project_id: uuid.UUID,
        platform_id: uuid.UUID,
        proposal_text: str,
        status: str = "applied",
    ) -> Application:
        application = Application(
            user_id=user_id,
            project_id=project_id,
            platform_id=platform_id,
            proposal_text=proposal_text,
            status=status,
        )
        self.db.add(application)
        self.db.commit()
        self.db.refresh(application)
        return application

    def list_by_user(
            self,
            user_id: uuid.UUID,
    ) -> list[Application]:
        result = self.db.execute(
            select(Application)
            .where(Application.user_id == user_id)
            .order_by(Application.created_at.desc())
        )
        return list(result.scalars().all())