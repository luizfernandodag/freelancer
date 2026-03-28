from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.schemas.platform import PlatformResponse
from app.services.platform_service import PlatformService

router = APIRouter(prefix="/platforms", tags=["platforms"])


@router.get("", response_model=list[PlatformResponse])
def list_platforms(db: Session = Depends(get_db)):
    service = PlatformService(db)
    return service.list_active_platforms()
