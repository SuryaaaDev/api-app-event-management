from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models.event import Event
from app.schemas.event import EventCreate, EventUpdate

router = APIRouter(prefix="/events", tags=["Events"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# CREATE EVENT
@router.post("/")
def create_event(data: EventCreate, db: Session = Depends(get_db)):
    event = Event(
        title=data.title,
        description=data.description,
        location=data.location,
        event_date=data.event_date
    )

    db.add(event)
    db.commit()
    db.refresh(event)

    return event


# LIST EVENT
@router.get("/")
def list_events(db: Session = Depends(get_db)):
    return db.query(Event).order_by(Event.event_date.asc()).all()


# DETAIL EVENT
@router.get("/{event_id}")
def detail_event(event_id: int, db: Session = Depends(get_db)):
    event = db.query(Event).filter(Event.id == event_id).first()

    if not event:
        raise HTTPException(status_code=404, detail="Event tidak ditemukan")

    return event


# UPDATE EVENT
@router.put("/{event_id}")
def update_event(event_id: int, data: EventUpdate, db: Session = Depends(get_db)):
    event = db.query(Event).filter(Event.id == event_id).first()

    if not event:
        raise HTTPException(status_code=404, detail="Event tidak ditemukan")

    if data.title:
        event.title = data.title
    if data.description is not None:
        event.description = data.description
    if data.location:
        event.location = data.location
    if data.event_date:
        event.event_date = data.event_date

    db.commit()
    db.refresh(event)

    return event


# DELETE EVENT
@router.delete("/{event_id}")
def delete_event(event_id: int, db: Session = Depends(get_db)):
    event = db.query(Event).filter(Event.id == event_id).first()

    if not event:
        raise HTTPException(status_code=404, detail="Event tidak ditemukan")

    db.delete(event)
    db.commit()

    return {"message": "Event berhasil dihapus"}
