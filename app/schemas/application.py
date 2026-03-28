import uuid
from datetime import datetime

from pydantic import BaseModel, ConfigDict

class ApplicationListItemResponse(BaseModel):
    id: uuid.UUID
    user_id: uuid.UUID
    project_id: uuid.UUID
    project_title: str
    platform_id: uuid.UUID
    proposal_text: str
    status: str
    created_at: datetime
    updated_at: datetime

class ApplicationResponse(BaseModel):
    id: uuid.UUID
    user_id: uuid.UUID
    project_id: uuid.UUID
    platform_id: uuid.UUID
    proposal_text: str
    status: str
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)