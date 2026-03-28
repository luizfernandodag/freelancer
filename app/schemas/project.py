import uuid
from datetime import datetime

from pydantic import BaseModel, ConfigDict


class ProjectResponse(BaseModel):
    id: uuid.UUID
    platform_id: uuid.UUID
    external_id: str
    title: str
    description: str | None
    budget: float | None
    url: str | None
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)