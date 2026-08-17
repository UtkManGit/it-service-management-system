from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from database import engine
from sqlalchemy import text
from fastapi import Depends
from sqlalchemy.orm import Session
from database import SessionLocal
from models import Ticket

app = FastAPI()

def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()

class TicketCreate(BaseModel):
    title: str
    description: str | None = None
    priority: str
class TicketUpdate(BaseModel):
    resolved: bool

tickets = [
    {
        "id": 1,
        "title": "WiFi not working",
        "priority": "HIGH",
        "resolved": False
    },
    {
        "id": 2,
        "title": "Printer offline",
        "priority": "LOW",
        "resolved": False
    }
]

@app.get("/")
def home():
    return {"message": "IT Service Management System is running"}

@app.get("/tickets")
def get_tickets(db: Session = Depends(get_db)):
    tickets = db.query(Ticket).all()

    return tickets

@app.post("/tickets")
def create_ticket(new_ticket: TicketCreate, db: Session = Depends(get_db)):

    ticket = Ticket(
    title=new_ticket.title,
    description=new_ticket.description,
    priority=new_ticket.priority,
    status="OPEN",
    resolved=False
    )

    db.add(ticket)
    db.commit()
    db.refresh(ticket)

    return ticket

@app.get("/tickets/{ticket_id}")
def get_ticket(ticket_id: int, db: Session = Depends(get_db)):

    ticket = db.query(Ticket).filter(Ticket.id == ticket_id).first()

    if ticket is None:
        raise HTTPException(
            status_code=404,
            detail="Ticket not found"
        )

    return ticket   

@app.patch("/tickets/{ticket_id}")
def update_ticket(
    ticket_id: int,
    update: TicketUpdate,
    db: Session = Depends(get_db)
):

    ticket = db.query(Ticket).filter(Ticket.id == ticket_id).first()

    if ticket is None:
        raise HTTPException(
            status_code=404,
            detail="Ticket not found"
        )

    ticket.resolved = update.resolved

    db.commit()
    db.refresh(ticket)

    return ticket

@app.delete("/tickets/{ticket_id}")
def delete_ticket(ticket_id: int, db: Session = Depends(get_db)):

    ticket = db.query(Ticket).filter(Ticket.id == ticket_id).first()

    if ticket is None:
        raise HTTPException(
            status_code=404,
            detail="Ticket not found"
        )

    db.delete(ticket)
    db.commit()

    return {
        "message": "Ticket deleted successfully"
    }