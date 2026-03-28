from fastapi import APIRouter
from app.api.routes.auth import router as auth_router
from app.api.routes.users import router as users_router
from app.api.routes.platforms import router as platforms_router
from app.api.routes.user_platform import router as user_platform_router
from app.api.routes.autopilot import router as autopilot_router
from app.api.routes.applications import router as applications_router
from app.api.routes.projects import router as projects_router

router = APIRouter()

router.include_router(auth_router)
router.include_router(users_router)
router.include_router(platforms_router)
router.include_router(user_platform_router)
router.include_router(autopilot_router)
router.include_router(applications_router)
router.include_router(projects_router)