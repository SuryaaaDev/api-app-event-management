from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models.ticket import Ticket
from app.models.event import Event
from app.models.category import Category
from app.schemas.ticket import TicketCreate, TicketUpdate

router = APIRouter(prefix="/tickets", tags=["Tickets"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# CREATE
@router.post("/")
def create_ticket(data: TicketCreate, db: Session = Depends(get_db)):
    if not db.query(Event).get(data.event_id):
        raise HTTPException(status_code=404, detail="Event tidak ditemukan")

    if not db.query(Category).get(data.category_id):
        raise HTTPException(status_code=404, detail="Kategori tidak ditemukan")

    ticket = Ticket(
        event_id=data.event_id,
        category_id=data.category_id,
        name=data.name,
        price=data.price,
        stock=data.stock
    )

    db.add(ticket)
    db.commit()
    db.refresh(ticket)
    return ticket


# READ ALL
@router.get("/")
def list_tickets(db: Session = Depends(get_db)):
    return db.query(Ticket).all()


# READ BY ID
@router.get("/{ticket_id}")
def get_ticket(ticket_id: int, db: Session = Depends(get_db)):
    ticket = db.query(Ticket).get(ticket_id)
    if not ticket:
        raise HTTPException(status_code=404, detail="Tiket tidak ditemukan")
    return ticket


# UPDATE
@router.put("/{ticket_id}")
def update_ticket(
    ticket_id: int,
    data: TicketUpdate,
    db: Session = Depends(get_db)
):
    ticket = db.query(Ticket).get(ticket_id)
    if not ticket:
        raise HTTPException(status_code=404, detail="Tiket tidak ditemukan")

    if data.name is not None:
        ticket.name = data.name
    if data.price is not None:
        ticket.price = data.price
    if data.stock is not None:
        ticket.stock = data.stock
    if data.category_id is not None:
        if not db.query(Category).get(data.category_id):
            raise HTTPException(status_code=404, detail="Kategori tidak ditemukan")
        ticket.category_id = data.category_id

    db.commit()
    db.refresh(ticket)
    return ticket


# DELETE
@router.delete("/{ticket_id}")
def delete_ticket(ticket_id: int, db: Session = Depends(get_db)):
    ticket = db.query(Ticket).get(ticket_id)
    if not ticket:
        raise HTTPException(status_code=404, detail="Tiket tidak ditemukan")

    db.delete(ticket)
    db.commit()
    return {"message": "Tiket berhasil dihapus"}
