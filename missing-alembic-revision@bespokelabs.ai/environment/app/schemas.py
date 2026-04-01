from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel, Field


class JobCreate(BaseModel):
    name: str = Field(min_length=1, max_length=200)
    payload: str = Field(min_length=1, max_length=10000)
    priority: int = Field(ge=1, le=5)


class JobOut(BaseModel):
    id: int
    name: str
    payload: str
    priority: int
    status: str
    created_at: datetime

    model_config = {"from_attributes": True}
