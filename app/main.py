from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from .database import SessionLocal, engine, Base
from . import models, schemas, crud
from .ai import generate_summary, detect_patterns, answer_query

# Create tables automatically
Base.metadata.create_all(bind=engine)

app = FastAPI()


# Dependency to get DB session (SAFE)
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Root endpoint
@app.get("/")
def home():
    return {"message": "MedChronos API is running"}


# =========================
# CRUD OPERATIONS
# =========================

# CREATE event
@app.post("/events/", response_model=schemas.MedicalEvent)
def create_event(event: schemas.MedicalEventCreate, db: Session = Depends(get_db)):
    return crud.create_event(db, event)


# GET all events (with filtering + date filtering)
@app.get("/events/", response_model=list[schemas.MedicalEvent])
def read_events(
    skip: int = 0,
    limit: int = 10,
    event_type: str = None,
    tag: str = None,
    days: int = None,
    db: Session = Depends(get_db)
):
    return crud.get_events(
        db,
        skip=skip,
        limit=limit,
        event_type=event_type,
        tag=tag,
        days=days
    )


# GET single event
@app.get("/events/{event_id}", response_model=schemas.MedicalEvent)
def read_event(event_id: int, db: Session = Depends(get_db)):
    db_event = crud.get_event(db, event_id)
    if db_event is None:
        raise HTTPException(status_code=404, detail="Event not found")
    return db_event


# UPDATE event
@app.put("/events/{event_id}", response_model=schemas.MedicalEvent)
def update_event(event_id: int, event: schemas.MedicalEventCreate, db: Session = Depends(get_db)):
    db_event = crud.update_event(db, event_id, event)
    if db_event is None:
        raise HTTPException(status_code=404, detail="Event not found")
    return db_event


# DELETE event
@app.delete("/events/{event_id}")
def delete_event(event_id: int, db: Session = Depends(get_db)):
    db_event = crud.delete_event(db, event_id)
    if db_event is None:
        raise HTTPException(status_code=404, detail="Event not found")
    return {"message": "Event deleted successfully"}


# =========================
# ANALYTICS
# =========================

# STATS endpoint
@app.get("/stats")
def get_stats(db: Session = Depends(get_db)):
    return crud.get_stats(db)


# =========================
# AI (RAG) ENDPOINTS - SRS COMPLIANT
# =========================

# 🔹 VISIT PREPARATION (SUMMARY)
@app.post("/analyze/visit-prep")
def visit_prep(days: int = 7, db: Session = Depends(get_db)):
    events = crud.get_events(db, days=days)
    summary = generate_summary(events)
    return {"summary": summary}


# 🔹 PATTERN DETECTION
@app.post("/analyze/patterns")
def patterns(days: int = 30, db: Session = Depends(get_db)):
    events = crud.get_events(db, days=days)
    result = detect_patterns(events)
    return {"patterns": result}


# 🔹 FREE QUERY
@app.post("/analyze/query")
def query(question: str, days: int = 30, db: Session = Depends(get_db)):
    events = crud.get_events(db, days=days)
    answer = answer_query(events, question)
    return {"answer": answer}








