import uuid

from sqlalchemy.orm import Session

from app.repositories.application_repository import ApplicationRepository
from app.repositories.project_repository import ProjectRepository
from app.schemas.application import ApplicationListItemResponse


class ApplicationService:
    def __init__(self, db: Session):
        self.application_repository = ApplicationRepository(db)
        self.project_repository = ProjectRepository(db)

    def list_user_applications(
        self,
        user_id: uuid.UUID,
    ) -> list[ApplicationListItemResponse]:
        applications = self.application_repository.list_by_user(user_id)

        result: list[ApplicationListItemResponse] = []

        for application in applications:
            project = self.project_repository.get_by_id(application.project_id)

            project_title = project.title if project else "Unknown project"

            result.append(
                ApplicationListItemResponse(
                    id=application.id,
                    user_id=application.user_id,
                    project_id=application.project_id,
                    project_title=project_title,
                    platform_id=application.platform_id,
                    proposal_text=application.proposal_text,
                    status=application.status,
                    created_at=application.created_at,
                    updated_at=application.updated_at,
                )
            )

        return result