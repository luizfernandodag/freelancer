from sqlalchemy.orm import Session

from app.models.project import Project
from app.repositories.project_repository import ProjectRepository


class ProjectService:
    def __init__(self, db: Session):
        self.project_repository = ProjectRepository(db)

    def list_projects(self) -> list[Project]:
        return self.project_repository.list_all()

