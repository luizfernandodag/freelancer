from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.deps import get_db, get_current_user
from app.models.user import User
from app.schemas.user_platform import UserPlatformCreate, UserPlatformResponse
from app.schemas.user_platform_dashboard import UserPlatformDashboardResponse
from app.services.user_platform_service import UserPlatformService

router = APIRouter(prefix="/user-platforms", tags=["user-platforms"])


@router.get("", response_model=list[UserPlatformDashboardResponse])
def list_user_platforms(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    service = UserPlatformService(db)
    return service.list_user_platform_dashboard(user_id=current_user.id)


@router.post("", response_model=UserPlatformResponse)
def connect_user_platform(
    data: UserPlatformCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    service = UserPlatformService(db)

    try:
        return service.connect_platform(
            user_id=current_user.id,
            data=data,
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

from fastapi import HTTPException


@router.delete("/{platform_id}")
def disconnect_user_platform(
    platform_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    service = UserPlatformService(db)

    try:
        return service.disconnect_platform(
            user_id=current_user.id,
            platform_id=platform_id,
        )
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))