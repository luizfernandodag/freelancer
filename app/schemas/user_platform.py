import uuid

from pydantic import BaseModel, ConfigDict


class UserPlatformCreate(BaseModel):
    platform_id: uuid.UUID
    credentials: str | None = None


class UserPlatformResponse(BaseModel):
    id: uuid.UUID
    user_id: uuid.UUID
    platform_id: uuid.UUID
    is_connected: bool
    credentials: str | None

    model_config = ConfigDict(from_attributes=True)
