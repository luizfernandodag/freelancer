import uuid

from app.ai.proposal_generator import generate_proposal
from app.repositories.application_repository import ApplicationRepository
from app.repositories.platform_repositories import PlatformRepository
from app.repositories.project_repository import ProjectRepository
from app.scrapers.factory import get_scraper
from app.services.user_platform_service import UserPlatformService


class AutopilotService:
    def __init__(self, db):
        self.db = db
        self.user_platform_service = UserPlatformService(db)
        self.platform_repository = PlatformRepository(db)
        self.project_repository = ProjectRepository(db)
        self.application_repository = ApplicationRepository(db)

    def apply_to_projects(self, user_id: uuid.UUID):
        debug = {
            "user_id": str(user_id),
            "user_platforms_count": 0,
            "connected_platforms_count": 0,
            "platforms_processed": [],
            "saved_projects": [],
            "saved_applications": [],
        }

        user_platforms = self.user_platform_service.user_platform_repository.list_by_user(user_id)
        debug["user_platforms_count"] = len(user_platforms)

        connected_platforms = [p for p in user_platforms if p.is_connected]
        debug["connected_platforms_count"] = len(connected_platforms)

        for user_platform in connected_platforms:
            platform = self.platform_repository.get_by_id(user_platform.platform_id)

            if not platform:
                debug["platforms_processed"].append(
                    {
                        "platform_id": str(user_platform.platform_id),
                        "status": "platform_not_found",
                    }
                )
                continue

            scraper = get_scraper(platform.slug)
            jobs = scraper.get_jobs()

            platform_info = {
                "platform_id": str(platform.id),
                "slug": platform.slug,
                "jobs_found": len(jobs),
                "saved": 0,
                "skipped_existing": 0,
                "applications_saved": 0,
            }

            for job in jobs:
                project = self.project_repository.get_by_platform_and_external_id(
                    platform_id=platform.id,
                    external_id=job["external_id"],
                )

                if not project:
                    project = self.project_repository.create(
                        platform_id=platform.id,
                        external_id=job["external_id"],
                        title=job["title"],
                        description=job.get("description"),
                        budget=job.get("budget"),
                        url=job.get("url"),
                    )

                    platform_info["saved"] += 1
                    debug["saved_projects"].append(
                        {
                            "id": str(project.id),
                            "external_id": project.external_id,
                            "title": project.title,
                        }
                    )
                else:
                    platform_info["skipped_existing"] += 1

                proposal = generate_proposal(job)
                scraper.apply(job, proposal)

                existing_application = self.application_repository.get_by_user_and_project(
                    user_id=user_id,
                    project_id=project.id,
                )

                if not existing_application:
                    application = self.application_repository.create(
                        user_id=user_id,
                        project_id=project.id,
                        platform_id=platform.id,
                        proposal_text=proposal,
                        status="applied",
                    )
                    platform_info["applications_saved"] += 1
                    debug["saved_applications"].append(
                        {
                            "id": str(application.id),
                            "project_id": str(project.id),
                            "status": application.status,
                        }
                    )

            debug["platforms_processed"].append(platform_info)

        return debug