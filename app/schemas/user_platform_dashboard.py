import uuid

from pydantic import BaseModel


class UserPlatformDashboardResponse(BaseModel):
    platform_id: uuid.UUID
    name: str
    slug: str
    connected: bool
