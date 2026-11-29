
from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field


class AgentCreate(BaseModel):

    name: str = Field(
        min_length=2,
        max_length=100
    )

    description: str | None = None


class AgentUpdate(BaseModel):
    name: str | None = Field(
        default=None,
        min_length=2,
        max_length=100
    )
    description: str | None = None


class AgentResponse(BaseModel):

    id: int
    name: str
    description: str | None
    status: str
    created_at: datetime | None = None

    model_config = ConfigDict(from_attributes=True)


class AgentStatusUpdate(BaseModel):

    status: str = Field(
        pattern="^(active|inactive|suspended)$"
    )
