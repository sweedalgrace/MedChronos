from sqlalchemy import Column, Integer, String, DateTime, Text
from datetime import datetime
from .database import Base

class MedicalEvent(Base):
    __tablename__ = "medical_events"

    id = Column(Integer, primary_key=True, index=True)
    event_type = Column(String, nullable=False)
    title = Column(String, nullable=False)
    description = Column(Text, nullable=True)
    severity = Column(Integer, nullable=True)
    value = Column(String, nullable=True)
    unit = Column(String, nullable=True)
    tags = Column(String, nullable=True)
    event_date = Column(DateTime, default=datetime.utcnow)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow)
