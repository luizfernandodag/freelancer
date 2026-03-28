import uuid

from pydantic import BaseModel, ConfigDict


class PlatformResponse(BaseModel):
    id: uuid.UUID
    name: str
    slug: str
    automation_mode: str
    is_active: bool

    model_config = ConfigDict(from_attributes=True)
