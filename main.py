from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from database import engine
from sqlalchemy import text

app = FastAPI()

class TicketCreate(BaseModel):
    title: str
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
def get_tickets():
    with engine.connect() as connection:
        result = connection.execute(
            text("SELECT * FROM tickets ORDER BY id")
        )

        tickets_from_db = []

        for row in result:
            tickets_from_db.append({
                "id": row.id,
                "title": row.title,
                "priority": row.priority,
                "resolved": row.resolved
            })

        return tickets_from_db

@app.post("/tickets")
def create_ticket(new_ticket: TicketCreate):
    with engine.connect() as connection:
        result = connection.execute(
            text("""
                INSERT INTO tickets (title, priority)
                VALUES (:title, :priority)
                RETURNING id, title, priority, resolved
            """),
            {
                "title": new_ticket.title,
                "priority": new_ticket.priority
            }
        )

        connection.commit()

        row = result.fetchone()

        return {
            "id": row.id,
            "title": row.title,
            "priority": row.priority,
            "resolved": row.resolved
        }

@app.get("/tickets/{ticket_id}")
def get_ticket(ticket_id: int):
    with engine.connect() as connection:
        result = connection.execute(
            text("""
                SELECT * FROM tickets
                WHERE id = :ticket_id
            """),
            {
                "ticket_id": ticket_id
            }
        )

        row = result.fetchone()

        if row is None:
            raise HTTPException(
                status_code=404,
                detail="Ticket not found"
            )

        return {
            "id": row.id,
            "title": row.title,
            "priority": row.priority,
            "resolved": row.resolved
        }
    
@app.patch("/tickets/{ticket_id}")
def update_ticket(ticket_id: int, update: TicketUpdate):
    with engine.connect() as connection:
        result = connection.execute(
            text("""
                UPDATE tickets
                SET resolved = :resolved
                WHERE id = :ticket_id
                RETURNING id, title, priority, resolved
            """),
            {
                "resolved": update.resolved,
                "ticket_id": ticket_id
            }
        )

        row = result.fetchone()

        if row is None:
            raise HTTPException(
                status_code=404,
                detail="Ticket not found"
            )

        connection.commit()

        return {
            "id": row.id,
            "title": row.title,
            "priority": row.priority,
            "resolved": row.resolved
        }
    
@app.delete("/tickets/{ticket_id}")
def delete_ticket(ticket_id: int):
    with engine.connect() as connection:
        result = connection.execute(
            text("""
                DELETE FROM tickets
                WHERE id = :ticket_id
                RETURNING id
            """),
            {
                "ticket_id": ticket_id
            }
        )

        row = result.fetchone()

        if row is None:
            raise HTTPException(
                status_code=404,
                detail="Ticket not found"
            )

        connection.commit()

        return {
            "message": "Ticket deleted successfully"
        }