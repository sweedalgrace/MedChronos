from sqlalchemy.orm import Session
from sqlalchemy import func
from datetime import datetime, timedelta
from . import models, schemas

# Create a new medical event
def create_event(db: Session, event: schemas.MedicalEventCreate):
    db_event = models.MedicalEvent(
        event_type=event.event_type,
        title=event.title,
        description=event.description,
        severity=event.severity,
        value=event.value,
        unit=event.unit,
        tags=event.tags,
        event_date=event.event_date
    )
    db.add(db_event)
    db.commit()
    db.refresh(db_event)
    return db_event


# Get all events with filtering + date filtering
def get_events(
    db: Session,
    skip: int = 0,
    limit: int = 10,
    event_type: str = None,
    tag: str = None,
    days: int = None
):
    query = db.query(models.MedicalEvent)

    # Filter by event_type
    if event_type:
        query = query.filter(models.MedicalEvent.event_type == event_type)

    # Filter by tag
    if tag:
        query = query.filter(models.MedicalEvent.tags.contains(tag))

    # Filter by last N days
    if days:
        cutoff_date = datetime.utcnow() - timedelta(days=days)
        query = query.filter(models.MedicalEvent.event_date >= cutoff_date)

    # Sort latest first
    query = query.order_by(models.MedicalEvent.event_date.desc())

    return query.offset(skip).limit(limit).all()


# Get single event
def get_event(db: Session, event_id: int):
    return db.query(models.MedicalEvent).filter(models.MedicalEvent.id == event_id).first()


# Delete event
def delete_event(db: Session, event_id: int):
    event = db.query(models.MedicalEvent).filter(models.MedicalEvent.id == event_id).first()
    if event:
        db.delete(event)
        db.commit()
    return event


# Update event
def update_event(db: Session, event_id: int, event: schemas.MedicalEventCreate):
    db_event = db.query(models.MedicalEvent).filter(models.MedicalEvent.id == event_id).first()

    if not db_event:
        return None

    for key, value in event.dict(exclude_unset=True).items():
        setattr(db_event, key, value)

    db.commit()
    db.refresh(db_event)
    return db_event


# Get statistics
def get_stats(db: Session):
    # Total events
    total_events = db.query(func.count(models.MedicalEvent.id)).scalar()

    # Events grouped by type
    events_by_type = (
        db.query(models.MedicalEvent.event_type, func.count(models.MedicalEvent.id))
        .group_by(models.MedicalEvent.event_type)
        .all()
    )

    # Latest event
    latest_event = (
        db.query(models.MedicalEvent)
        .order_by(models.MedicalEvent.event_date.desc())
        .first()
    )

    return {
        "total_events": total_events,
        "events_by_type": [
            {"event_type": et, "count": count}
            for et, count in events_by_type
        ],
        "latest_event": latest_event
    }



