from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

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
    return tickets

@app.post("/tickets")
def create_ticket(new_ticket: TicketCreate):
    ticket = {
        "id": len(tickets) + 1,
        "title": new_ticket.title,
        "priority": new_ticket.priority,
        "resolved": False
    }

    tickets.append(ticket)

    return ticket

@app.get("/tickets/{ticket_id}")
def get_ticket(ticket_id: int):

    for ticket in tickets:
        if ticket["id"] == ticket_id:
            return ticket

    raise HTTPException(
        status_code=404,
        detail="Ticket not found"
    )

@app.patch("/tickets/{ticket_id}")
def update_ticket(ticket_id: int, update: TicketUpdate):

    for ticket in tickets:
        if ticket["id"] == ticket_id:
            ticket["resolved"] = update.resolved
            return ticket

    raise HTTPException(
        status_code=404,
        detail="Ticket not found"
    )

@app.delete("/tickets/{ticket_id}")
def delete_ticket(ticket_id: int):

    for ticket in tickets:
        if ticket["id"] == ticket_id:
            tickets.remove(ticket)

            return {
                "message": "Ticket deleted successfully"
            }

    raise HTTPException(
        status_code=404,
        detail="Ticket not found"
    )