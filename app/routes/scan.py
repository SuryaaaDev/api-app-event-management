from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models.ticket import Ticket

router = APIRouter(prefix="/scan")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
def scan_ticket(code: str, db: Session = Depends(get_db)):
    ticket = db.query(Ticket).filter(Ticket.ticket_code == code).first()

    if not ticket:
        raise HTTPException(status_code=404, detail="Tiket tidak valid")

    if ticket.status == "used":
        raise HTTPException(status_code=400, detail="Tiket sudah digunakan")

    ticket.status = "used"
    db.commit()

    return {"status": "ok", "message": "Tiket valid"}
