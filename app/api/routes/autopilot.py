from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_db, get_current_user
from app.models.user import User
from app.services.autopilot_service import AutopilotService

router = APIRouter(prefix="/run", tags=["autopilot"])


@router.post("")
def run_autopilot(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    service = AutopilotService(db)
    result = service.apply_to_projects(current_user.id)
    return {"status": "Autopilot executed", "debug": result}