from pydantic import BaseModel
from typing import Optional
from datetime import datetime

# Base schema (common fields)
class MedicalEventBase(BaseModel):
    event_type: str
    title: str
    description: Optional[str] = None
    severity: Optional[int] = None
    value: Optional[str] = None
    unit: Optional[str] = None
    tags: Optional[str] = None
    event_date: Optional[datetime] = None


# For creating new event
class MedicalEventCreate(MedicalEventBase):
    pass


# For response (what API returns)
class MedicalEvent(MedicalEventBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
