import uuid

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.project import Project


class ProjectRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_platform_and_external_id(
        self,
        platform_id: uuid.UUID,
        external_id: str,
    ) -> Project | None:
        result = self.db.execute(
            select(Project).where(
                Project.platform_id == platform_id,
                Project.external_id == external_id,
            )
        )
        return result.scalars().first()

    def create(
        self,
        platform_id: uuid.UUID,
        external_id: str,
        title: str,
        description: str | None = None,
        budget: float | None = None,
        url: str | None = None,
        status: str = "found",
    ) -> Project:
        project = Project(
            platform_id=platform_id,
            external_id=external_id,
            title=title,
            description=description,
            budget=budget,
            url=url,
            status=status,
        )
        self.db.add(project)
        self.db.commit()
        self.db.refresh(project)
        return project

    def get_by_id(
            self,
            project_id: uuid.UUID,
    ) -> Project | None:
        result = self.db.execute(
            select(Project).where(Project.id == project_id)
        )
        return result.scalars().first()